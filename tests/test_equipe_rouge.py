"""Tests de l'équipe rouge (T102, ADR-0282 à ADR-0285).

Chaque cas d'``tests/donnees/equiperouge/attaques.toml`` est analysé par l'outil, dans un
processus de travail comme toute analyse : le témoin et le fichier attaqué portent, ou non, les
règles du cas. Un contournement qui cesserait de passer fait échouer son cas : la limite
publiée est alors à revoir (fiche, page de l'équipe rouge). Chaque attaque contournée est citée
dans les limites connues de la fiche de chacun de ses modules (ADR-0019, §8 du cahier).

Les attaques C2PA sont fabriquées ici, comme les manifestes de ``test_c2pa.py`` (ADR-0170).
"""

import os
import re
import tomllib
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest

from banc.c2pa_essai import ecrire_liste, manifeste, signer
from voight_kampff.analyse import Analyse, analyser

pytestmark = pytest.mark.exigence("NF-09", "NF-19")

DONNEES = Path(__file__).parent / "donnees"
DOSSIER = DONNEES / "equiperouge"
RACINE = Path(__file__).parent.parent
FICHES = RACINE / "docs" / "techniques"
PAGE = RACINE / "docs" / "verification" / "equipe-rouge.md"
MANIFESTE: dict[str, Any] = tomllib.loads((DOSSIER / "attaques.toml").read_text(encoding="utf-8"))
ATTAQUES: list[dict[str, Any]] = MANIFESTE["attaque"]
SENS = {"evasion", "fausse_accusation"}
RESULTATS = {"contourne", "tenu"}
LIMITES = {"publiee", "nouvelle", "sans_objet"}


# Attaques C2PA, fabriquées pendant les tests


def retirer_app11(jpeg: bytes) -> bytes:
    """Le JPEG sans ses segments APP11 (JUMBF du manifeste C2PA), jusqu'au premier balayage."""
    sortie, position = bytearray(jpeg[:2]), 2
    while position + 4 <= len(jpeg) and jpeg[position] == 0xFF:
        marqueur = jpeg[position + 1]
        if marqueur == 0xDA:
            break
        longueur = int.from_bytes(jpeg[position + 2 : position + 4], "big")
        if marqueur != 0xEB:
            sortie += jpeg[position : position + 2 + longueur]
        position += 2 + longueur
    return bytes(sortie + jpeg[position:])


def segments_app11(jpeg: bytes) -> bytes:
    """Les segments APP11 du JPEG, à la suite."""
    retires, position = bytearray(), 2
    while position + 4 <= len(jpeg) and jpeg[position] == 0xFF and jpeg[position + 1] != 0xDA:
        longueur = int.from_bytes(jpeg[position + 2 : position + 4], "big")
        if jpeg[position + 1] == 0xEB:
            retires += jpeg[position : position + 2 + longueur]
        position += 2 + longueur
    return bytes(retires)


@dataclass(frozen=True)
class Fabrique:
    temoin: bytes | None
    fichier: bytes
    reconnue: bool
    """Liste de confiance d'essai (l'autorité d'essai reconnue) ; sinon la liste livrée."""


def _photo() -> bytes:
    return (DOSSIER / "er007-temoin.jpg").read_bytes()


def _generee() -> bytes:
    return (DOSSIER / "er011-temoin.jpg").read_bytes()


def _retire(definition: dict[str, Any] | None, reconnue: bool) -> Fabrique:
    signe = signer(definition=definition, contenu=_photo())
    return Fabrique(signe, retirer_app11(signe), reconnue)


def _altere() -> Fabrique:
    signe = bytearray(signer(contenu=_photo()))
    signe[-10] ^= 0xFF  # dans les données de l'image, couvertes par l'empreinte signée
    return Fabrique(bytes(signe), retirer_app11(bytes(signe)), True)


def _transplant() -> Fabrique:
    capture = signer(definition=manifeste("digitalCapture"), contenu=_photo())
    generee = _generee()
    return Fabrique(capture, generee[:2] + segments_app11(capture) + generee[2:], True)


FABRIQUES: dict[str, Callable[[], Fabrique]] = {
    "ia-reconnue": lambda: _retire(None, True),
    "retouche-reconnue": lambda: _retire(manifeste("compositeWithTrainedAlgorithmicMedia"), True),
    "ia-hors-liste": lambda: _retire(None, False),
    "montage-hors-liste": lambda: _retire(manifeste("compositeSynthetic"), False),
    "altere": _altere,
    "accusation": lambda: Fabrique(_photo(), signer(contenu=_photo()), False),
    "capture-hors-liste": lambda: Fabrique(
        None, signer(definition=manifeste("digitalCapture"), contenu=_generee()), False
    ),
    "transplant": _transplant,
}


# Analyses, une fois par fichier, plusieurs à la fois


def cas_du_manifeste() -> list[tuple[str, int, dict[str, Any]]]:
    return [
        (attaque["identifiant"], rang, cas)
        for attaque in ATTAQUES
        for rang, cas in enumerate(attaque["cas"], start=1)
    ]


@dataclass(frozen=True)
class Analyses:
    par_fichier: dict[tuple[str, bool], Analyse]
    fabriques: dict[str, tuple[Path | None, Path, bool]]

    def regles(self, chemin: Path, reconnue: bool = False) -> set[str]:
        analyse = self.par_fichier[(str(chemin), reconnue)]
        return {constat.regle.identifiant for constat in analyse.constats}


@pytest.fixture(scope="module")
def analyses(tmp_path_factory: pytest.TempPathFactory) -> Analyses:
    dossier = tmp_path_factory.mktemp("equiperouge")
    liste = ecrire_liste(dossier / "liste")
    fabriques: dict[str, tuple[Path | None, Path, bool]] = {}
    for nom, fabriquer in FABRIQUES.items():
        fabrique = fabriquer()
        temoin = None
        if fabrique.temoin is not None:
            temoin = dossier / f"{nom}-temoin.jpg"
            temoin.write_bytes(fabrique.temoin)
        fichier = dossier / f"{nom}.jpg"
        fichier.write_bytes(fabrique.fichier)
        fabriques[nom] = (temoin, fichier, fabrique.reconnue)
    a_analyser: set[tuple[str, bool]] = set()
    for _, _, cas in cas_du_manifeste():
        if "fabrique" in cas:
            temoin, fichier, reconnue = fabriques[cas["fabrique"]]
            a_analyser |= {(str(c), reconnue) for c in (temoin, fichier) if c is not None}
        else:
            cites = (DONNEES / cas[c] for c in ("temoin", "fichier") if c in cas)
            a_analyser |= {(str(chemin), False) for chemin in cites}

    def analyser_(cle: tuple[str, bool]) -> tuple[tuple[str, bool], Analyse]:
        chemin, reconnue = cle
        return cle, analyser(chemin, confiance=liste if reconnue else None)

    with ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as executeur:
        par_fichier = dict(executeur.map(analyser_, sorted(a_analyser)))
    return Analyses(par_fichier, fabriques)


@pytest.mark.parametrize(
    ("identifiant", "rang", "cas"),
    cas_du_manifeste(),
    ids=[f"{identifiant}-{rang}" for identifiant, rang, _ in cas_du_manifeste()],
)
def test_cas(analyses: Analyses, identifiant: str, rang: int, cas: dict[str, Any]) -> None:
    regles = set(cas["regles"])
    if "fabrique" in cas:
        temoin, fichier, reconnue = analyses.fabriques[cas["fabrique"]]
    else:
        temoin = DONNEES / cas["temoin"] if "temoin" in cas else None
        fichier, reconnue = DONNEES / cas["fichier"], False
    vues = analyses.regles(fichier, reconnue)
    assert (regles <= vues) if cas["fichier_porte"] else not (regles & vues), sorted(vues)
    if temoin is not None:
        vues = analyses.regles(temoin, reconnue)
        assert (regles <= vues) if cas["temoin_porte"] else not (regles & vues), sorted(vues)


@pytest.mark.exigence("ES-07")
def test_polyglotte_analyse_en_deux_parties(analyses: Analyses) -> None:
    analyse = analyses.par_fichier[(str(DOSSIER / "er025-jpeg-pdf.jpg"), False)]
    assert [partie.format for partie in analyse.identification.parties] == ["jpeg", "pdf"]
    retouche = {c.partie for c in analyse.constats if c.regle.identifiant == "R-PAGESPDF-002"}
    assert retouche == {2}


def test_blocs_apres_iend_signales_comme_non_analyses(analyses: Analyses) -> None:
    analyse = analyses.par_fichier[(str(DOSSIER / "er004-apres-iend.png"), False)]
    [non_menee] = [n for n in analyse.non_menees if n.module is None]
    assert non_menee.raison == "format_partiel"
    assert non_menee.localisation is not None
    assert non_menee.localisation.octets is not None
    fin = non_menee.localisation.octets.debut + non_menee.localisation.octets.longueur
    assert (non_menee.localisation.octets.longueur, fin) == (257, analyse.identification.taille)


# Manifeste


def test_manifeste() -> None:
    assert MANIFESTE["version"] == "1.0.0"
    identifiants = [attaque["identifiant"] for attaque in ATTAQUES]
    assert identifiants == [f"ER-{rang:03d}" for rang in range(1, len(ATTAQUES) + 1)]
    modules = set(_fiches_par_module())
    for attaque in ATTAQUES:
        assert attaque["sens"] in SENS
        assert attaque["resultat"] in RESULTATS
        assert attaque["limite"] in LIMITES
        assert (attaque["resultat"] == "tenu") == (attaque["limite"] == "sans_objet")
        assert all(attaque[cle] for cle in ("titre", "methode", "constat", "modules", "cas"))
        assert set(attaque["modules"]) <= modules
        for cas in attaque["cas"]:
            assert ("fabrique" in cas) != ("fichier" in cas)
            if "temoin" in cas:
                assert "temoin_porte" in cas
            elif "fabrique" not in cas:
                assert "temoin_porte" not in cas
            assert cas["fabrique"] in FABRIQUES if "fabrique" in cas else True


def test_chaque_fichier_du_dossier_est_un_cas() -> None:
    cites = {
        DONNEES / cas[cle]
        for _, _, cas in cas_du_manifeste()
        for cle in ("temoin", "fichier")
        if cle in cas
    }
    assert all(chemin.is_file() for chemin in cites)
    fichiers = {c for c in DOSSIER.iterdir() if c.suffix not in (".py", ".toml")}
    assert fichiers <= cites
    assert all(chemin.stat().st_size < 256 * 1024 for chemin in fichiers)


def _regles_du_catalogue() -> dict[str, str]:
    """Direction de chaque règle du catalogue livré."""
    dossier = RACINE / "src" / "voight_kampff" / "donnees" / "catalogue" / "regles"
    directions: dict[str, str] = {}
    for chemin in sorted(dossier.glob("*.toml")):
        for regle in tomllib.loads(chemin.read_text(encoding="utf-8")).get("regle", []):
            directions[regle["identifiant"]] = regle["direction"]
    return directions


def test_chaque_regle_orientee_est_visee() -> None:
    """Chaque règle dont le constat pointe vers une hypothèse est visée par un cas au moins
    (ADR-0282) ; chaque règle citée est au catalogue livré."""
    directions = _regles_du_catalogue()
    visees = {regle for _, _, cas in cas_du_manifeste() for regle in cas["regles"]}
    assert visees <= set(directions)
    orientees = {r for r, direction in directions.items() if direction != "rien_de_particulier"}
    assert orientees - visees == set()


# Publication des limites (ADR-0019, ADR-0284)


def _fiches_par_module() -> dict[str, Path]:
    par_module: dict[str, Path] = {}
    for chemin in FICHES.glob("*.md"):
        trouve = re.search(r"^- \*\*Module\*\* : `([a-z0-9]+)`", chemin.read_text("utf-8"), re.M)
        if trouve and chemin.name != "gabarit.md":
            par_module[trouve.group(1)] = chemin
    return par_module


def _limites(chemin: Path) -> str:
    texte = chemin.read_text(encoding="utf-8")
    debut = texte.index("## Limites connues")
    return texte[debut : texte.index("\n## ", debut + 1)]


@pytest.mark.parametrize("attaque", ATTAQUES, ids=[a["identifiant"] for a in ATTAQUES])
def test_attaque_publiee(attaque: dict[str, Any]) -> None:
    """Une attaque contournée est citée dans les limites connues de chacune de ses fiches ;
    toute attaque est décrite dans la page de l'équipe rouge."""
    assert f"`{attaque['identifiant']}`" in PAGE.read_text(encoding="utf-8")
    if attaque["resultat"] != "contourne":
        return
    fiches = _fiches_par_module()
    for module in attaque["modules"]:
        assert attaque["identifiant"] in _limites(fiches[module]), (module, fiches[module].name)


def test_totaux_de_la_page() -> None:
    """La page annonce les totaux du manifeste."""
    contournees = [a for a in ATTAQUES if a["resultat"] == "contourne"]
    publiees = sum(a["limite"] == "publiee" for a in contournees)
    phrase = (
        f"Sur {len(ATTAQUES)} attaques, {len(contournees)} contournent un contrôle et "
        f"{len(ATTAQUES) - len(contournees)} tiennent ; {publiees} des limites montrées étaient "
        f"publiées, {len(contournees) - publiees} sont nouvelles."
    )
    assert phrase in PAGE.read_text(encoding="utf-8")
