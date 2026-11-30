"""Lancement du processus de travail et réception de ses messages (ADR-0036, ADR-0062, ADR-0065).

Le processus principal ne lit jamais le fichier pour l'interpréter : il transmet un descripteur
déjà ouvert, envoie la configuration une fois l'isolation annoncée, puis valide chaque ligne
reçue, dans cet ordre : taille, JSON strict, schéma, modèle, place dans le protocole.

Après l'isolation vient l'identification : les parties reconnues (ADR-0071). Les résultats
arrivent ensuite partie par partie, chaque module actif dans l'ordre pour chaque partie du
périmètre ; une partie hors périmètre est déclarée non analysée ici, pas par le travail. Viennent
enfin, s'il y en a, les parties extraites par un module : un message « extraction » les annonce,
puis leurs résultats arrivent de la même façon (ADR-0224).

Un texte collé (ADR-0233) n'a pas de descripteur : ses octets suivent la configuration sur
l'entrée standard du travail, qui en annonce la longueur.

Chaque constat doit dire ce que fixe sa règle du catalogue : gabarit, catégorie, direction,
fondement, niveau (ADR-0090). Tout écart arrête le processus de travail. Les modules terminés
gardent leurs résultats ; les autres deviennent des analyses non menées, avec la raison de
l'arrêt, et l'analyse est interrompue (ADR-0056). Un délai et des tailles, fixés par ADR-0077,
bornent l'échange ; sous macOS, la mémoire du travail est surveillée pendant l'attente
(ADR-0080).
"""

import os
import queue
import signal
import subprocess
import sys
import threading
import time
from collections.abc import Callable, Collection, Mapping, Sequence
from dataclasses import dataclass, field
from typing import IO, Any

from voight_kampff import schemas
from voight_kampff._limites import DELAI, DELAI_ARRET
from voight_kampff._orchestration import catalogue as catalogues
from voight_kampff._orchestration import confiance as listes
from voight_kampff._orchestration import surveillance
from voight_kampff._orchestration.catalogue import Catalogue
from voight_kampff._orchestration.confiance import ListeDeConfiance
from voight_kampff._orchestration.manifestes import Manifeste, selectionner
from voight_kampff._protocole import (
    TAILLE_MAX_CONFIGURATION,
    TAILLE_MAX_MESSAGE,
    TAILLE_MAX_SORTIE,
    MessageInvalide,
    decoder,
    encoder,
)
from voight_kampff._regles import Regle, conforme
from voight_kampff.rapport.modele import (
    NOMBRE_MAX_VISUALISATIONS,
    RAISONS_D_INTERRUPTION,
    VERSION_SCHEMA,
    Constat,
    Couverture,
    Dependance,
    EtatIsolation,
    EtatTechnique,
    Localisation,
    ManqueIsolation,
    NiveauIsolation,
    NonMenee,
    Observation,
    Partie,
    RaisonNonMenee,
    TechniqueCouverte,
    Visualisation,
    plages_non_reconnues,
    verifier_extraites,
    verifier_parties,
)

__all__ = ["DELAI", "SANS_DESCRIPTEUR", "ResultatTravail", "commande_travail", "executer"]

_RAISONS_DU_FICHIER = frozenset(
    {RaisonNonMenee.FORMAT_PARTIEL, RaisonNonMenee.FICHIER_TRONQUE, RaisonNonMenee.LIMITE_DEPASSEE}
)
"""Raisons qu'une analyse non menée sans module peut porter quand elle vient du travail."""

_RAISONS_DU_MOTEUR = frozenset(
    {
        RaisonNonMenee.ERREUR_MODULE,
        RaisonNonMenee.LIMITE_DEPASSEE,
        RaisonNonMenee.MEMOIRE_DEPASSEE,
    }
)
"""Raisons posées par le moteur à la place des résultats d'un module (ADR-0060)."""

_RAISONS_D_UN_MODULE = _RAISONS_DU_MOTEUR | {
    RaisonNonMenee.FORMAT_PARTIEL,
    RaisonNonMenee.FICHIER_TRONQUE,
    RaisonNonMenee.REFERENCE_MANQUANTE,
    RaisonNonMenee.RESEAU_DESACTIVE,
    RaisonNonMenee.DOCUMENT_NUMERISE,
}

_ISOLATION_INCONNUE = EtatIsolation(NiveauIsolation.REDUITE, tuple(ManqueIsolation))
"""Retenue si le processus de travail s'arrête avant d'annoncer son isolation."""


def _avec_manque(isolation: EtatIsolation, manque: ManqueIsolation) -> EtatIsolation:
    manques = {*isolation.manques, manque}
    return EtatIsolation(NiveauIsolation.REDUITE, tuple(m for m in ManqueIsolation if m in manques))


def _arret_par_le_temps(code: int) -> bool:
    """Processus tué par sa limite de temps processeur (``SIGXCPU``, ADR-0078)."""
    return sys.platform != "win32" and code == -signal.SIGXCPU


def _raison_de_l_arret(processus: "subprocess.Popen[bytes]", echeance: float) -> RaisonNonMenee:
    """Raison d'un flux fermé avant la fin : limite de temps processeur, ou arrêt anormal."""
    try:
        code = processus.wait(max(0.0, min(DELAI_ARRET, echeance - time.monotonic())))
    except subprocess.TimeoutExpired:
        return RaisonNonMenee.ARRET_PROCESSUS
    return (
        RaisonNonMenee.DELAI_DEPASSE
        if _arret_par_le_temps(code)
        else RaisonNonMenee.ARRET_PROCESSUS
    )


@dataclass(frozen=True, slots=True)
class ResultatTravail:
    """Ce que le processus de travail a établi pour un fichier, validé par le principal.

    La soumission (ADR-0075) y ajoute le nom, la taille et l'empreinte du processus principal,
    la version du catalogue et les techniques hors de cette version (T15) ; le rapport (T16),
    la version de l'outil.
    """

    parties: tuple[Partie, ...] | None
    """Parties reconnues par le travail ; ``None`` s'il s'est arrêté avant de les envoyer."""
    isolation: EtatIsolation
    couverture: Couverture
    observations: tuple[Observation, ...]
    constats: tuple[Constat, ...]
    non_menees: tuple[NonMenee, ...]
    dependances: tuple[Dependance, ...]
    empreinte: str | None
    """Empreinte recalculée en fin d'analyse ; comparée à celle du principal (ES-08)."""
    visualisations: tuple[Visualisation, ...] = ()
    extraites: tuple[Partie, ...] = ()
    """Parties extraites par un module, à la suite des parties reconnues (ADR-0224)."""

    @property
    def interrompue(self) -> bool:
        """Analyse interrompue, hors garantie de reproductibilité (ADR-0023)."""
        return any(non_menee.raison in RAISONS_D_INTERRUPTION for non_menee in self.non_menees)


SANS_DESCRIPTEUR = -1
"""Passé à la commande du travail pour un texte collé, qui n'a pas de descripteur (ADR-0233)."""


def commande_travail(descripteur: int) -> list[str]:
    """Commande du processus de travail : Python isolé (``-I``), sans fichier ``.pyc`` (``-B``) ;
    ``--texte`` pour un texte collé (``SANS_DESCRIPTEUR``)."""
    commande = [sys.executable, "-I", "-B", "-m", "voight_kampff._travail"]
    if descripteur == SANS_DESCRIPTEUR:
        return [*commande, "--texte"]
    return [*commande, "--descripteur", str(descripteur)]


def executer(
    descripteur: int | None,
    manifestes: Sequence[Manifeste],
    desactives: Collection[str] = (),
    *,
    catalogue: Catalogue | None = None,
    confiance: ListeDeConfiance | None = None,
    taille: int | None = None,
    texte: bytes | None = None,
    delai: float = DELAI,
    commande: Callable[[int], Sequence[str]] = commande_travail,
) -> ResultatTravail:
    """Analyse le fichier ouvert en ``descripteur`` dans un processus de travail neuf.

    ``manifestes`` est dans l'ordre d'exécution (``decouvrir``) ; ``desactives`` nomme les
    modules désactivés par l'utilisateur. ``catalogue`` vaut par défaut le catalogue livré,
    validé avec ces manifestes, et ``confiance`` la liste de confiance livrée (ADR-0171).
    ``taille``, celle que le principal a hachée, borne les parties reçues ; à défaut, celle du
    descripteur. ``texte``, sans descripteur (``None``), est un texte collé, envoyé après la
    configuration (ADR-0233). ``commande`` remplace, pour les tests, le processus de travail
    livré.
    """
    if (descripteur is None) == (texte is None):
        raise ValueError("executer : un descripteur ou un texte, l'un des deux")
    actifs, eteints = selectionner(manifestes, desactives)
    if catalogue is None:
        catalogue = catalogues.charger(manifestes)
    if confiance is None:
        confiance = listes.charger()
    identifiants = {manifeste.identifiant for manifeste in actifs}
    regles = {
        regle.identifiant: regle for regle in catalogue.regles if regle.module in identifiants
    }
    if texte is not None:
        taille_hachee = len(texte)
    elif taille is not None or descripteur is None:
        taille_hachee = taille or 0
    else:
        taille_hachee = os.fstat(descripteur).st_size
    reception = _Reception(actifs, regles, taille_hachee)
    configuration = encoder(
        {
            "version_schema": VERSION_SCHEMA,
            "modules": [
                {
                    "identifiant": manifeste.identifiant,
                    "formats": list(manifeste.formats),
                    "directions": list(manifeste.directions),
                    "bibliotheques": list(manifeste.bibliotheques),
                    "extrait": list(manifeste.extrait),
                }
                for manifeste in actifs
            ],
            "regles": catalogue.configuration(identifiants),
            "confiance": confiance.configuration(),
        }
        | ({} if texte is None else {"texte": len(texte)})
    )
    if len(configuration) > TAILLE_MAX_CONFIGURATION:
        raise ValueError("configuration : trop longue pour le processus de travail")
    if texte is not None:
        configuration += texte
    echeance = time.monotonic() + delai
    with _lancer(descripteur, commande) as processus:
        try:
            reception.surveiller(surveillance.memoire_depassee(processus.pid))
            reception.recevoir(processus, configuration, echeance)
        except _Interruption as interruption:
            reception.interrompre(interruption.raison)
        finally:
            if processus.poll() is None:
                processus.kill()
            processus.wait(DELAI_ARRET)
    return reception.resultat(manifestes, {manifeste.identifiant for manifeste in eteints})


# Lancement


def _environnement() -> dict[str, str]:
    """Environnement vidé ; Windows ne démarre pas Python sans ``SYSTEMROOT``.

    Seule valeur fixée : un fil pour OpenBLAS, que numpy charge à son import (ADR-0185). Le
    module ``doublejpeg`` ne s'en sert pas, et un fil par cœur, chacun avec sa mémoire, pourrait
    dépasser la limite de mémoire du processus de travail sur une machine à nombreux cœurs.
    """
    environnement = {"OPENBLAS_NUM_THREADS": "1"}
    if sys.platform == "win32" and "SYSTEMROOT" in os.environ:  # pragma: no cover - CI Windows
        environnement["SYSTEMROOT"] = os.environ["SYSTEMROOT"]
    return environnement


def _lancer(
    descripteur: int | None, commande: Callable[[int], Sequence[str]]
) -> "subprocess.Popen[bytes]":
    """Lance le processus de travail ; seuls le fichier et les trois flux standard sont hérités.

    Sans descripteur (texte collé), seuls les trois flux le sont."""
    options: dict[str, Any] = {
        "stdin": subprocess.PIPE,
        "stdout": subprocess.PIPE,
        # Jamais lue ni recopiée : rien de ce que le processus de travail y écrit n'est gardé.
        "stderr": subprocess.DEVNULL,
        "env": _environnement(),
        "close_fds": True,
    }
    if descripteur is None:
        return subprocess.Popen(commande(SANS_DESCRIPTEUR), **options)  # noqa: S603
    if sys.platform == "win32":  # pragma: no cover - exécuté par la CI Windows
        import msvcrt

        handle = msvcrt.get_osfhandle(descripteur)
        os.set_handle_inheritable(handle, True)
        try:
            options["startupinfo"] = subprocess.STARTUPINFO(
                lpAttributeList={"handle_list": [handle]}
            )
            return subprocess.Popen(commande(handle), **options)  # noqa: S603 - commande fixe
        finally:
            os.set_handle_inheritable(handle, False)
    return subprocess.Popen(commande(descripteur), pass_fds=(descripteur,), **options)  # noqa: S603


# Lecture bornée de la sortie


@dataclass(frozen=True, slots=True)
class _Evenement:
    ligne: bytes | None = None
    """Ligne complète, saut de ligne compris ; absente pour un événement de flux."""
    raison: RaisonNonMenee | None = None
    """Raison d'arrêt détectée par la lecture : ligne ou sortie trop longue, ligne coupée."""


_FIN_DU_FLUX = _Evenement()


def _lire(flux: IO[bytes], file: "queue.Queue[_Evenement]") -> None:
    total = 0
    while ligne := flux.readline(TAILLE_MAX_MESSAGE + 1):
        total += len(ligne)
        if len(ligne) > TAILLE_MAX_MESSAGE or total > TAILLE_MAX_SORTIE:
            # Le contexte d'un module refuse ces tailles avant l'envoi : seul un travail
            # défaillant ou compromis les dépasse (ADR-0078).
            file.put(_Evenement(raison=RaisonNonMenee.MESSAGE_INVALIDE))
            return
        if not ligne.endswith(b"\n"):
            file.put(_Evenement(raison=RaisonNonMenee.MESSAGE_INVALIDE))
            return
        file.put(_Evenement(ligne=ligne))
    file.put(_FIN_DU_FLUX)


def _ecrire(flux: IO[bytes], donnees: bytes) -> None:
    try:
        flux.write(donnees)
        flux.close()
    except (OSError, ValueError):
        pass  # processus de travail arrêté, tube fermé : la lecture le constatera


# Réception


class _Interruption(Exception):
    """Arrêt de l'échange, avec la raison qui rendra l'analyse non menée."""

    def __init__(self, raison: RaisonNonMenee) -> None:
        super().__init__(raison)
        self.raison = raison


def _invalide(condition: bool) -> None:
    if not condition:
        raise _Interruption(RaisonNonMenee.MESSAGE_INVALIDE)


@dataclass(slots=True)
class _Module:
    """Un module actif sur une partie du périmètre."""

    manifeste: Manifeste
    partie: int
    observations: list[Observation] = field(default_factory=list)
    constats: list[Constat] = field(default_factory=list)
    non_menees: list[NonMenee] = field(default_factory=list)
    visualisations: list[Visualisation] = field(default_factory=list)
    remplace: bool = False
    """Résultats remplacés par une raison du moteur : plus rien n'est admis ensuite."""
    applicable: bool | None = None
    """Fixé par le message « module » ; ``None`` tant que le module n'est pas terminé."""

    @property
    def vide(self) -> bool:
        return not (self.observations or self.constats or self.non_menees or self.visualisations)

    def etat(self) -> EtatTechnique:
        if not self.applicable:
            return EtatTechnique.NON_APPLICABLE
        if not self.non_menees:
            return EtatTechnique.APPLIQUEE
        if self.observations or self.constats or self.visualisations:
            return EtatTechnique.PARTIELLE
        return EtatTechnique.NON_MENEE


class _Reception:
    """Suit le protocole message par message ; tout écart lève :class:`_Interruption`."""

    def __init__(
        self, actifs: Sequence[Manifeste], regles: Mapping[str, Regle], taille: int
    ) -> None:
        self._actifs = tuple(actifs)
        self._regles = regles
        """Règles des modules actifs, par identifiant : chaque constat doit suivre la sienne."""
        self._taille = taille
        self._parties: tuple[Partie, ...] | None = None
        self._extraites: tuple[Partie, ...] | None = None
        """Parties extraites, une fois le message « extraction » reçu."""
        self._modules: list[_Module] = []
        """Modules attendus, partie par partie ; connus à la réception de l'identification."""
        self._rang = 0
        self._identifiants: set[str] = set()
        self._isolation: EtatIsolation | None = None
        self._dependances: tuple[Dependance, ...] | None = None
        self._non_menees_du_fichier: list[NonMenee] = []
        self._empreinte: str | None = None
        self._interruption: RaisonNonMenee | None = None
        self._memoire_depassee: Callable[[], bool] | None = None
        self._memoire_non_surveillee = False
        self._visualisations = 0
        """Visualisations admises, toutes parties confondues : le rapport en admet 16 (ADR-0281)."""

    def surveiller(self, memoire_depassee: Callable[[], bool] | None) -> None:
        """Sous macOS, mesure la mémoire du travail pendant l'attente (ADR-0080)."""
        self._memoire_depassee = memoire_depassee
        self._memoire_non_surveillee = sys.platform == "darwin" and memoire_depassee is None

    # Déroulé

    def recevoir(
        self, processus: "subprocess.Popen[bytes]", configuration: bytes, echeance: float
    ) -> None:
        if processus.stdin is None or processus.stdout is None:
            raise RuntimeError("processus de travail lancé sans ses tubes")
        evenements: queue.Queue[_Evenement] = queue.Queue()
        threading.Thread(target=_lire, args=(processus.stdout, evenements), daemon=True).start()

        premier = self._message(evenements, processus, echeance)
        _invalide(premier["type"] == "isolation")
        self._isolation = EtatIsolation.depuis_dict(premier["isolation"])
        if self._memoire_non_surveillee:  # pragma: no cover - exécuté par la CI macOS
            self._isolation = _avec_manque(self._isolation, ManqueIsolation.MEMOIRE)
        # La configuration part seulement maintenant : le travail a fini de se verrouiller.
        ecriture = threading.Thread(
            target=_ecrire, args=(processus.stdin, configuration), daemon=True
        )
        ecriture.start()

        second = self._message(evenements, processus, echeance)
        _invalide(second["type"] == "identification")
        self._traiter(second)
        while self._empreinte is None:
            self._traiter(self._message(evenements, processus, echeance))
        dernier = self._evenement(evenements, echeance)
        _invalide(dernier is _FIN_DU_FLUX)
        try:
            code = processus.wait(max(0.0, echeance - time.monotonic()))
        except subprocess.TimeoutExpired:
            raise _Interruption(RaisonNonMenee.DELAI_DEPASSE) from None
        if code != 0:
            raise _Interruption(RaisonNonMenee.ARRET_PROCESSUS)

    def _evenement(self, evenements: "queue.Queue[_Evenement]", echeance: float) -> _Evenement:
        while True:
            reste = max(0.0, echeance - time.monotonic())
            attente = reste if self._memoire_depassee is None else min(reste, surveillance.PERIODE)
            try:
                return evenements.get(timeout=attente)
            except queue.Empty:
                if attente >= reste:
                    raise _Interruption(RaisonNonMenee.DELAI_DEPASSE) from None
                if self._memoire_depassee is not None and self._memoire_depassee():
                    raise _Interruption(RaisonNonMenee.MEMOIRE_DEPASSEE) from None

    def _message(
        self,
        evenements: "queue.Queue[_Evenement]",
        processus: "subprocess.Popen[bytes]",
        echeance: float,
    ) -> dict[str, Any]:
        evenement = self._evenement(evenements, echeance)
        if evenement.raison is not None:
            raise _Interruption(evenement.raison)
        if evenement.ligne is None:  # flux fermé avant le message de fin
            raise _Interruption(_raison_de_l_arret(processus, echeance))
        try:
            message = decoder(evenement.ligne)
            schemas.valider("messages", message)
        except (MessageInvalide, schemas.DocumentInvalide):
            raise _Interruption(RaisonNonMenee.MESSAGE_INVALIDE) from None
        return message

    # Messages

    def _traiter(self, message: dict[str, Any]) -> None:
        try:
            match message["type"]:
                case "identification":
                    _invalide(self._parties is None)
                    self._identification(message["parties"])
                case "extraction":
                    self._extraction(message["parties"])
                case "observation":
                    self._observation(Observation.depuis_dict(message["observation"]))
                case "constat":
                    self._constat(Constat.depuis_dict(message["constat"]))
                case "non_menee":
                    self._non_menee(NonMenee.depuis_dict(message["non_menee"]))
                case "visualisation":
                    self._visualisation(Visualisation.depuis_dict(message["visualisation"]))
                case "module":
                    self._fin_de_module(message["module"], message["partie"], message["applicable"])
                case "versions":
                    _invalide(self._dependances is None)
                    self._versions(message["dependances"])
                case "fin":
                    _invalide(self._rang == len(self._modules) and self._dependances is not None)
                    self._empreinte = message["empreinte"]
                case _:  # « isolation » une seconde fois
                    raise _Interruption(RaisonNonMenee.MESSAGE_INVALIDE)
        except (ValueError, TypeError, KeyError):
            # Invariant du modèle refusé ; le message d'erreur, qui peut citer un nom de
            # champ, n'est pas gardé.
            raise _Interruption(RaisonNonMenee.MESSAGE_INVALIDE) from None

    def _identification(self, documents: list[dict[str, Any]]) -> None:
        parties = tuple(Partie.depuis_dict(document) for document in documents)
        verifier_parties(parties, self._taille)
        self._parties = parties
        self._modules = [
            _Module(manifeste, partie.rang)
            for partie in parties
            if partie.dans_perimetre
            for manifeste in self._actifs
        ]

    def _extraction(self, documents: list[dict[str, Any]]) -> None:
        """Parties extraites : une fois, après les modules des parties reconnues (ADR-0224).

        Chacune vient d'un module actif qui a fini sur son contenant sans que ses résultats
        soient écartés, et dont le manifeste permet d'extraire son format.
        """
        _invalide(self._parties is not None and self._extraites is None)
        _invalide(self._rang == len(self._modules) and self._dependances is None)
        parties = self._parties or ()
        extraites = tuple(Partie.depuis_dict(document) for document in documents)
        verifier_extraites(extraites, parties)
        executes = {(m.manifeste.identifiant, m.partie): m for m in self._modules}
        for extraite in extraites:
            origine = extraite.origine
            module = executes.get((origine.module, origine.contenant)) if origine else None
            _invalide(module is not None and bool(module.applicable) and not module.remplace)
            _invalide(module is not None and extraite.format in module.manifeste.extrait)
        self._extraites = extraites
        self._modules.extend(
            _Module(manifeste, partie.rang) for partie in extraites for manifeste in self._actifs
        )

    def _courant(self, identifiant: str | None, partie: int | None) -> _Module:
        """Module en cours : les modules rendent leurs résultats un par un, dans l'ordre."""
        _invalide(self._rang < len(self._modules))
        module = self._modules[self._rang]
        _invalide(identifiant == module.manifeste.identifiant and not module.remplace)
        _invalide(partie == module.partie)
        return module

    def _observation(self, observation: Observation) -> None:
        module = self._courant(observation.module, observation.partie)
        _invalide(observation.identifiant.startswith(f"{observation.module}/"))
        _invalide(observation.identifiant not in self._identifiants)
        self._identifiants.add(observation.identifiant)
        module.observations.append(observation)

    def _constat(self, constat: Constat) -> None:
        module = self._courant(constat.module, constat.partie)
        siennes = {observation.identifiant for observation in module.observations}
        _invalide(set(constat.donnees) <= siennes)
        _invalide(constat.direction in module.manifeste.directions)
        regle = self._regles.get(constat.regle.identifiant)
        _invalide(regle is not None and conforme(regle, constat))
        module.constats.append(constat)

    def _visualisation(self, visualisation: Visualisation) -> None:
        module = self._courant(visualisation.module, visualisation.partie)
        if self._visualisations < NOMBRE_MAX_VISUALISATIONS:
            self._visualisations += 1
            module.visualisations.append(visualisation)
            return
        # Au-delà, la visualisation est écartée et le module, partiel sur cette partie : une
        # limite du rapport, comme une limite de l'analyse (ADR-0281, ERR-0015). Une seule
        # analyse non menée par module et par partie, quel que soit le nombre d'écartées.
        limite = NonMenee(
            RaisonNonMenee.LIMITE_DEPASSEE, module.manifeste.identifiant, partie=module.partie
        )
        if limite not in module.non_menees:
            module.non_menees.append(limite)

    def _non_menee(self, non_menee: NonMenee) -> None:
        if non_menee.module is None:
            _invalide(non_menee.raison in _RAISONS_DU_FICHIER)
            rangs = {partie.rang for partie in self._parties or ()}
            _invalide(non_menee.partie is None or non_menee.partie in rangs)
            self._non_menees_du_fichier.append(non_menee)
            return
        module = self._courant(non_menee.module, non_menee.partie)
        _invalide(non_menee.raison in _RAISONS_D_UN_MODULE)
        if non_menee.raison in _RAISONS_DU_MOTEUR:
            # Les résultats du module ont été écartés : la raison est seule (ADR-0060).
            _invalide(module.vide)
            module.remplace = True
        module.non_menees.append(non_menee)

    def _fin_de_module(self, identifiant: str, partie: int, applicable: bool) -> None:
        _invalide(self._rang < len(self._modules))
        module = self._modules[self._rang]
        _invalide(identifiant == module.manifeste.identifiant and partie == module.partie)
        _invalide(applicable or module.vide)
        module.applicable = applicable
        self._rang += 1

    def _versions(self, dependances: list[dict[str, Any]]) -> None:
        lues = tuple(Dependance.depuis_dict(dependance) for dependance in dependances)
        # Exactement les bibliothèques des modules actifs, dans l'ordre de leurs noms (ADR-0120).
        attendues = sorted({nom for m in self._actifs for nom in m.bibliotheques})
        _invalide([dependance.nom for dependance in lues] == attendues)
        self._dependances = lues

    # Résultat

    def interrompre(self, raison: RaisonNonMenee) -> None:
        self._interruption = raison

    def resultat(self, manifestes: Sequence[Manifeste], eteints: set[str]) -> ResultatTravail:
        executes = {
            (module.manifeste.identifiant, module.partie): module for module in self._modules
        }
        techniques: list[TechniqueCouverte] = []
        observations: list[Observation] = []
        constats: list[Constat] = []
        non_menees: list[NonMenee] = []
        visualisations: list[Visualisation] = []
        for partie in (*(self._parties or ()), *(self._extraites or ())):
            # Ce que l'identification n'a pas pu analyser est déclaré ici (ADR-0056, ADR-0071).
            localisation = Localisation(octets=partie.octets)
            if partie.tronquee:
                non_menees.append(
                    NonMenee(RaisonNonMenee.FICHIER_TRONQUE, None, localisation, partie.rang)
                )
            if not partie.dans_perimetre:
                non_menees.append(
                    NonMenee(RaisonNonMenee.HORS_PERIMETRE, None, localisation, partie.rang)
                )
                continue
            for manifeste in manifestes:
                identifiant, version, rang = manifeste.identifiant, manifeste.version, partie.rang
                module = executes.get((identifiant, rang))
                if identifiant in eteints or module is None:
                    techniques.append(
                        TechniqueCouverte(identifiant, EtatTechnique.NON_MENEE, version, rang)
                    )
                    non_menees.append(
                        NonMenee(RaisonNonMenee.MODULE_DESACTIVE, identifiant, partie=rang)
                    )
                elif module.applicable is None:  # pas terminé : ses résultats sont écartés
                    # Seule une interruption laisse un module inachevé : « fin » exige les autres.
                    raison = self._interruption or RaisonNonMenee.ARRET_PROCESSUS
                    techniques.append(
                        TechniqueCouverte(identifiant, EtatTechnique.NON_MENEE, version, rang)
                    )
                    non_menees.append(NonMenee(raison, identifiant, partie=rang))
                else:
                    techniques.append(TechniqueCouverte(identifiant, module.etat(), version, rang))
                    observations.extend(module.observations)
                    constats.extend(module.constats)
                    non_menees.extend(module.non_menees)
                    visualisations.extend(module.visualisations)
        if self._parties:
            non_menees.extend(
                NonMenee(RaisonNonMenee.FORMAT_PARTIEL, localisation=Localisation(octets=plage))
                for plage in plages_non_reconnues(self._parties, self._taille)
            )
        non_menees.extend(self._non_menees_du_fichier)
        if self._interruption is not None:
            non_menees.append(NonMenee(self._interruption))
        return ResultatTravail(
            parties=self._parties,
            extraites=self._extraites or (),
            isolation=self._isolation or _ISOLATION_INCONNUE,
            couverture=Couverture(tuple(techniques), ()),
            observations=tuple(observations),
            constats=tuple(constats),
            non_menees=tuple(non_menees),
            dependances=self._dependances or (),
            empreinte=self._empreinte if self._interruption is None else None,
            visualisations=tuple(visualisations),
        )
