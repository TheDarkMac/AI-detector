"""Tests du processus principal face à un vrai processus de travail ou à un factice (T12, T13).

Chaque test lance au moins un interpréteur. Le factice (``travail_factice.py``) exécute le vrai
déroulé avec des analyseurs de test, ou écrit des lignes choisies pour simuler un processus de
travail défaillant ou compromis (ES-04, M-10).
"""

import hashlib
import io
import os
import subprocess
import sys
import time
from collections.abc import Callable, Collection, Iterator, Sequence
from datetime import UTC, datetime
from importlib import metadata
from pathlib import Path
from types import SimpleNamespace
from typing import Any, cast
from xml.parsers import expat

import pytest
from bureautique import core, docx_
from catalogues import CATALOGUE, CONFIANCE
from echantillons import boite
from medias import (
    donnee,
    element_ilst,
    id3v2,
    meta_itunes,
    mp3,
    quicktime,
    texte_id3,
    texte_qt,
)
from metadonnees import Sous, app1_exif, indefini, jpeg_meta, nombres, pdf_info, tiff
from systeme import MANQUES_ATTENDUS

from voight_kampff._orchestration import manifestes, travail
from voight_kampff._orchestration.catalogue import Catalogue
from voight_kampff._orchestration.manifestes import Manifeste, ModuleInconnu
from voight_kampff._orchestration.travail import ResultatTravail
from voight_kampff.analyse import Analyse
from voight_kampff.rapport.modele import (
    NOMBRE_MAX_VISUALISATIONS,
    Dependance,
    Direction,
    EtatIsolation,
    EtatTechnique,
    Identification,
    Localisation,
    ManqueIsolation,
    NiveauIsolation,
    NonMenee,
    Partie,
    Plage,
    RaisonNonMenee,
)

pytestmark = pytest.mark.exigence("ES-01", "ES-04", "NF-03")

FACTICE = Path(__file__).with_name("travail_factice.py")
PYPROJECT = Path(__file__).resolve().parents[1] / "pyproject.toml"
CONTENU = b"VKFT" + bytes(range(256)) * 4
PDF = b"%PDF-1.7\n1 0 obj<<>>endobj\ntrailer<<>>\n%%EOF\n"
DELAI_COURT = 3.0


def manifeste(
    identifiant: str,
    formats: Sequence[str] = ("jpeg",),
    requiert: Sequence[str] = (),
    extrait: Sequence[str] = (),
) -> Manifeste:
    return Manifeste(
        identifiant=identifiant,
        version="1.0",
        formats=tuple(formats),
        exigences=("F-10",),
        regles=(),
        fiche="test",
        directions=(Direction.RIEN_DE_PARTICULIER,),
        requiert=tuple(requiert),
        extrait=tuple(extrait),
    )


def executer(
    descripteur: int,
    livres: Sequence[Manifeste],
    desactives: Collection[str] = (),
    *,
    catalogue: Catalogue = CATALOGUE,
    **options: Any,
) -> ResultatTravail:
    """Le vrai ``executer``, avec par défaut le catalogue des modules factices."""
    return travail.executer(descripteur, livres, desactives, catalogue=catalogue, **options)


def mesure() -> list[str]:
    """Mesure de couverture dans le processus de travail lancé par le test.

    L'environnement vidé (ADR-0065) empêche coverage de s'inviter seul dans l'interpréteur.
    Seulement pour un processus qui se termine de lui-même : arrêté de force pendant qu'il
    écrit ses mesures, il laisserait un fichier corrompu qui fait échouer ``coverage combine``.
    Et seulement sans restrictions : restreint, il ne peut plus les écrire (ADR-0083).
    """
    return ["-m", "coverage", "run", "--parallel-mode", f"--rcfile={PYPROJECT}"]


def factice(scenario: str, *, mesure_couverture: bool = False) -> Callable[[int], list[str]]:
    def commande(descripteur: int) -> list[str]:
        script = [str(FACTICE), scenario, "--descripteur", str(descripteur)]
        if mesure_couverture:
            return [sys.executable, "-I", "-B", *mesure(), *script, "--sans-restriction"]
        return [sys.executable, "-I", "-B", *script]

    return commande


def ouvrir(chemin: Path, contenu: bytes) -> int:
    chemin.write_bytes(contenu)
    return os.open(chemin, os.O_RDONLY | getattr(os, "O_BINARY", 0))


@pytest.fixture
def descripteur(tmp_path: Path) -> Iterator[int]:
    ouvert = ouvrir(tmp_path / "analyse.bin", CONTENU)
    yield ouvert
    os.close(ouvert)


@pytest.fixture
def pdf(tmp_path: Path) -> Iterator[int]:
    ouvert = ouvrir(tmp_path / "document.pdf", PDF)
    yield ouvert
    os.close(ouvert)


def analyse_de(resultat: ResultatTravail, taille: int = len(CONTENU)) -> Analyse:
    """Le résultat doit toujours donner une analyse valide : le modèle vérifie la cohérence."""
    assert resultat.parties
    return Analyse(
        identification=Identification(
            nom="analyse.bin",
            format_reel=resultat.parties[0].format,
            taille=taille,
            empreinte=resultat.empreinte or "0" * 64,
            date_analyse=datetime(2026, 10, 26, tzinfo=UTC),
            parties=resultat.parties,
            extraites=resultat.extraites,
        ),
        isolation=resultat.isolation,
        couverture=resultat.couverture,
        observations=resultat.observations,
        constats=resultat.constats,
        non_menees=resultat.non_menees,
        dependances=resultat.dependances,
        catalogue=CATALOGUE.version,
        confiance=CONFIANCE,
        regles=CATALOGUE.regles,
        visualisations=resultat.visualisations,
    )


def etats(resultat: ResultatTravail, partie: int = 1) -> dict[str, EtatTechnique]:
    techniques = resultat.couverture.techniques
    return {t.module: t.etat for t in techniques if t.partie == partie}


def raisons(resultat: ResultatTravail) -> set[tuple[RaisonNonMenee, str | None]]:
    return {(non_menee.raison, non_menee.module) for non_menee in resultat.non_menees}


# Vrai processus de travail


def test_vrai_processus_identifie_le_format(pdf: int) -> None:
    resultat = executer(pdf, manifestes.decouvrir())
    assert resultat.parties == (Partie(1, "pdf", Plage(0, len(PDF)), fin_connue=True),)
    assert resultat.empreinte == hashlib.sha256(PDF).hexdigest()
    assert set(resultat.isolation.manques) == MANQUES_ATTENDUS
    assert (resultat.isolation.niveau is NiveauIsolation.COMPLETE) == (not MANQUES_ATTENDUS)
    # Modules d'image non applicables ; ceux du PDF partiels : l'échantillon n'a pas de startxref,
    # et c2pa-rs ne le lit pas : recherche d'un manifeste non menée (ADR-0169).
    etats = {t.module: t.etat for t in resultat.couverture.techniques}
    assert etats.pop("infopdf") is etats.pop("xmp") is EtatTechnique.PARTIELLE
    # Sans table de références croisées, aucune version ne se lit (ADR-0207).
    assert etats.pop("c2pa") is etats.pop("revisionspdf") is EtatTechnique.NON_MENEE
    assert etats.pop("pagespdf") is etats.pop("actifspdf") is EtatTechnique.NON_MENEE
    assert etats.pop("imagespdf") is etats.pop("caracteres") is EtatTechnique.NON_MENEE
    assert set(etats.values()) == {EtatTechnique.NON_APPLICABLE}
    assert not resultat.interrompue
    analyse_de(resultat, len(PDF))


@pytest.mark.exigence("F-10", "ES-05")
def test_vrai_processus_extrait_les_metadonnees(tmp_path: Path) -> None:
    # Modules livrés, dans un vrai processus de travail, sur l'échantillon de l'oracle (T20).
    contenu = (Path(__file__).parent / "donnees" / "metadonnees" / "photo.jpg").read_bytes()
    ouvert = ouvrir(tmp_path / "photo.jpg", contenu)
    try:
        resultat = executer(ouvert, manifestes.decouvrir())
    finally:
        os.close(ouvert)
    noms = {o.nom for o in resultat.observations}
    assert {"exif.ifd0.Make", "xmp.dc:creator", "iptc.Keywords"} <= noms
    assert "textepng.present" not in noms  # module non applicable au JPEG
    version = ".".join(str(n) for n in expat.version_info)
    assert resultat.dependances == (
        Dependance("c2pa-python", metadata.version("c2pa-python")),
        Dependance("expat", version),
        Dependance("numpy", metadata.version("numpy")),
    )
    assert {t.etat for t in resultat.couverture.techniques if t.module == "iptc"} == {
        EtatTechnique.APPLIQUEE
    }
    assert not resultat.interrompue
    analyse_de(resultat, len(contenu))


@pytest.mark.exigence("F-10", "ES-05")
def test_vrai_processus_extrait_les_metadonnees_d_un_pdf(tmp_path: Path) -> None:
    # Flux de références croisées et flux d'objets, mis à jour par exiftool (T21).
    dossier = Path(__file__).parent / "donnees" / "metadonnees"
    contenu = (dossier / "ghostscript.pdf").read_bytes()
    ouvert = ouvrir(tmp_path / "document.pdf", contenu)
    try:
        resultat = executer(ouvert, manifestes.decouvrir())
    finally:
        os.close(ouvert)
    valeurs = {o.nom: o.valeur for o in resultat.observations}
    assert valeurs["infopdf.Author"] == "Jeanne Exemple"
    assert valeurs["infopdf.chiffre"] is False
    assert str(valeurs["xmp.Iptc4xmpExt:DigitalSourceType"]).endswith("trainedAlgorithmicMedia")
    etats = {t.module: t.etat for t in resultat.couverture.techniques if t.version is not None}
    modules = ("infopdf", "xmp", "c2pa", "revisionspdf", "pagespdf", "actifspdf", "imagespdf")
    for module in (*modules, "caracteres"):
        assert etats.pop(module) is EtatTechnique.APPLIQUEE, module
    assert set(etats.values()) == {EtatTechnique.NON_APPLICABLE}
    assert not resultat.interrompue
    analyse_de(resultat, len(contenu))


@pytest.mark.exigence("F-10", "ES-05")
def test_vrai_processus_extrait_les_balises_d_une_video(tmp_path: Path) -> None:
    # Clés QuickTime écrites par ffmpeg, XMP ajouté par exiftool (T21, complément audio et vidéo).
    contenu = (Path(__file__).parent / "donnees" / "metadonnees" / "video.mp4").read_bytes()
    ouvert = ouvrir(tmp_path / "video.mp4", contenu)
    try:
        resultat = executer(ouvert, manifestes.decouvrir())
    finally:
        os.close(ouvert)
    valeurs = {o.nom: o.valeur for o in resultat.observations}
    assert str(valeurs["quicktime.mdta.encoder"]).startswith("Lavf")
    assert str(valeurs["xmp.Iptc4xmpExt:DigitalSourceType"]).endswith("trainedAlgorithmicMedia")
    etats = {t.module: t.etat for t in resultat.couverture.techniques if t.version is not None}
    assert etats.pop("quicktime") is etats.pop("xmp") is EtatTechnique.APPLIQUEE
    assert etats.pop("c2pa") is EtatTechnique.APPLIQUEE
    assert set(etats.values()) == {EtatTechnique.NON_APPLICABLE}
    assert not resultat.interrompue
    analyse_de(resultat, len(contenu))


@pytest.mark.exigence("F-10", "ES-05")
@pytest.mark.parametrize(
    ("fichier", "module", "attendus"),
    [
        (
            "document.docx",
            "ooxml",
            {"ooxml.core.dc:creator": "Jeanne Exemple", "ooxml.custom.Relu": True},
        ),
        (
            "document.odt",
            "odf",
            {"odf.meta:initial-creator": "Jeanne Exemple", "odf.meta:editing-cycles": 7},
        ),
    ],
)
def test_vrai_processus_extrait_les_proprietes_d_un_document(
    tmp_path: Path, fichier: str, module: str, attendus: dict[str, object]
) -> None:
    # Archive écrite par LibreOffice (T21, complément bureautique) : noms d'entrées en CP437,
    # décompression deflate et XML par expat, après les restrictions.
    contenu = (Path(__file__).parent / "donnees" / "metadonnees" / fichier).read_bytes()
    ouvert = ouvrir(tmp_path / fichier, contenu)
    try:
        resultat = executer(ouvert, manifestes.decouvrir())
    finally:
        os.close(ouvert)
    valeurs = {o.nom: o.valeur for o in resultat.observations}
    assert {cle: valeurs.get(cle) for cle in attendus} == attendus
    etats = {t.module: t.etat for t in resultat.couverture.techniques if t.version is not None}
    assert etats.pop(module) is etats.pop("c2pa") is EtatTechnique.APPLIQUEE
    # Complément bureautique de T52 : rien d'actif dans ces documents, mais le module est appliqué.
    assert etats.pop("actifsbureau") is EtatTechnique.APPLIQUEE
    assert valeurs["actifsbureau.macros"] == valeurs["actifsbureau.externes"] == 0
    # Complément de T80 : le texte du document est lu, sans caractère inhabituel.
    assert etats.pop("caracteres") is EtatTechnique.APPLIQUEE
    assert valeurs["caracteres.longueur"] == 7  # « Bonjour », écrit par LibreOffice
    # T81 : l'historique d'édition est lu (temps et cycles d'édition de l'échantillon).
    assert etats.pop("historique") is EtatTechnique.APPLIQUEE
    assert (valeurs["historique.duree"], valeurs["historique.revisions"]) == (62, 7)
    # Complément de T81 : l'échantillon n'a pas d'image, aucune n'est extraite.
    assert etats.pop("imagesbureau") is EtatTechnique.APPLIQUEE
    assert valeurs["imagesbureau.images"] == 0
    assert resultat.extraites == ()
    assert set(etats.values()) == {EtatTechnique.NON_APPLICABLE}
    assert not resultat.interrompue
    analyse_de(resultat, len(contenu))


@pytest.mark.exigence("F-10", "ES-05")
def test_vrai_processus_encodage_qu_expat_ne_lit_pas(tmp_path: Path) -> None:
    # Codec que le processus restreint ne peut plus charger sous Linux (windows-1252 : seccomp
    # refuse d'ouvrir son fichier ; sous macOS et Windows, il se charge et le document se lit en
    # entier), encodage inconnu : jamais une erreur du module (ERR-0012).
    for encodage, attendues in (
        ("windows-1252", ({RaisonNonMenee.FORMAT_PARTIEL}, set())),
        ("UTF-C", ({RaisonNonMenee.FORMAT_PARTIEL},)),
    ):
        declaration = f'<?xml version="1.0" encoding="{encodage}"?>'.encode()
        contenu = docx_(declaration + core("<dc:title>T</dc:title>"))
        ouvert = ouvrir(tmp_path / f"{encodage}.docx", contenu)
        try:
            resultat = executer(ouvert, manifestes.decouvrir())
        finally:
            os.close(ouvert)
        raisons = {n.raison for n in resultat.non_menees if n.module == "ooxml"}
        assert raisons in attendues, encodage
        assert not resultat.interrompue


@pytest.mark.exigence("F-10")
def test_vrai_processus_decode_les_textes_utf16_et_jis(tmp_path: Path) -> None:
    # Codecs chargés avant les restrictions (ADR-0079, ERR-0009) : étiquette XP en UTF-16LE,
    # commentaires UNICODE en UTF-16BE et JIS en Shift_JIS, titre PDF en UTF-16BE ; trames ID3
    # en UTF-16 des deux ordres, textes QuickTime en UTF-16BE, Shift_JIS et Mac Roman (T21).
    exif = tiff(
        (
            nombres(0x9C9D, 1, *"Jé".encode("utf-16-le"), 0, 0),
            Sous(
                0x8769,
                (indefini(0x9286, b"JIS\x00\x00\x00\x00\x00" + "テスト".encode("shift_jis")),),
            ),
        )
    )
    unicode = tiff((Sous(0x8769, (indefini(0x9286, b"UNICODE\x00" + "Jé".encode("utf-16-be")),)),))
    attendus = {
        "photo.jpg": (
            jpeg_meta(app1_exif(exif)),
            {"exif.ifd0.XPAuthor": "Jé", "exif.exif.UserComment": "テスト"},
        ),
        "unicode.jpg": (jpeg_meta(app1_exif(unicode)), {"exif.exif.UserComment": "Jé"}),
        "titre.pdf": (pdf_info(b"<</Title<FEFF004A00E9>>>"), {"infopdf.Title": "Jé"}),
        "chanson.mp3": (
            mp3(id3v2(texte_id3(b"TIT2", "Jé", encodage=1), texte_id3(b"TALB", "Jé", encodage=2))),
            {"id3.TIT2": "Jé", "id3.TALB": "Jé"},
        ),
        "chanson.m4a": (
            quicktime(
                boite(
                    b"udta",
                    texte_qt(b"\xa9nam", "Jé".encode("mac_roman"), langue=0)
                    + meta_itunes(
                        element_ilst(b"\xa9cmt", donnee(2, "Jé".encode("utf-16-be"))),
                        element_ilst(b"\xa9lyr", donnee(3, "テスト".encode("shift_jis"))),
                    ),
                )
            ),
            {
                "quicktime.udta.-nam": "Jé",
                "quicktime.ilst.-cmt": "Jé",
                "quicktime.ilst.-lyr": "テスト",
            },
        ),
    }
    for nom, (contenu, valeurs) in attendus.items():
        ouvert = ouvrir(tmp_path / nom, contenu)
        try:
            resultat = executer(ouvert, manifestes.decouvrir())
        finally:
            os.close(ouvert)
        lues = {o.nom: o.valeur for o in resultat.observations}
        assert {cle: lues.get(cle) for cle in valeurs} == valeurs, nom
        assert RaisonNonMenee.ERREUR_MODULE not in {n.raison for n in resultat.non_menees}


def test_vrai_processus_bibliotheques_des_seuls_modules_actifs(tmp_path: Path) -> None:
    contenu = (Path(__file__).parent / "donnees" / "metadonnees" / "photo.jpg").read_bytes()
    ouvert = ouvrir(tmp_path / "photo.jpg", contenu)
    try:
        # expat sert à xmp, ooxml, odf, actifsbureau, caracteres, historique et imagesbureau,
        # c2pa-python à c2pa, numpy à doublejpeg, dwtdct et ela : désactivés, ils ne sont plus
        # cités (ADR-0120).
        desactives = {"xmp", "ooxml", "odf", "actifsbureau", "caracteres", "historique", "c2pa"}
        desactives |= {"imagesbureau"}
        desactives |= {"doublejpeg", "dwtdct", "ela"}
        resultat = executer(ouvert, manifestes.decouvrir(), desactives=desactives)
    finally:
        os.close(ouvert)
    assert resultat.dependances == ()


def test_vrai_processus_format_non_reconnu(descripteur: int) -> None:
    resultat = executer(descripteur, manifestes.decouvrir())
    assert resultat.parties == ()
    assert resultat.empreinte == hashlib.sha256(CONTENU).hexdigest()
    assert not resultat.interrompue


def test_point_d_entree_mesure() -> None:
    # Sous coverage, et arrêté avant les restrictions faute de descripteur : le point d'entrée
    # et la réservation de la sortie sont mesurés, ce qu'un processus restreint ne permet pas.
    commande = [sys.executable, "-I", "-B", *mesure(), "-m", "voight_kampff._travail"]
    termine = subprocess.run(commande, capture_output=True, check=False)
    assert termine.returncode == 2
    assert b"--descripteur" in termine.stderr


def test_manque_ajoute_par_le_principal() -> None:
    # Sous macOS, si la mémoire ne peut pas être surveillée (ADR-0080).
    recue = EtatIsolation(NiveauIsolation.REDUITE, (ManqueIsolation.TEMPS,))
    assert travail._avec_manque(recue, ManqueIsolation.MEMOIRE) == EtatIsolation(
        NiveauIsolation.REDUITE, (ManqueIsolation.MEMOIRE, ManqueIsolation.TEMPS)
    )
    complete = EtatIsolation(NiveauIsolation.COMPLETE)
    assert travail._avec_manque(complete, ManqueIsolation.MEMOIRE).manques == (
        ManqueIsolation.MEMOIRE,
    )


def test_commande_du_processus_de_travail() -> None:
    assert travail.commande_travail(7) == [
        sys.executable,
        "-I",
        "-B",
        "-m",
        "voight_kampff._travail",
        "--descripteur",
        "7",
    ]


def test_vrai_processus_module_d_un_autre_format(pdf: int) -> None:
    resultat = executer(pdf, (manifeste("alpha"),))
    assert etats(resultat) == {"alpha": EtatTechnique.NON_APPLICABLE}
    assert resultat.non_menees == ()
    analyse_de(resultat, len(PDF))


# Déroulé réel avec des analyseurs de test


@pytest.mark.exigence("NF-10", "P-06")
def test_modules_isoles_les_uns_des_autres(descripteur: int) -> None:
    actifs = [manifeste("alpha"), manifeste("beta"), manifeste("gamma", ("png",))]
    resultat = executer(
        descripteur,
        (*actifs, manifeste("delta")),
        commande=factice("modules", mesure_couverture=True),
    )
    assert etats(resultat) == {
        "alpha": EtatTechnique.APPLIQUEE,
        "beta": EtatTechnique.NON_MENEE,
        "gamma": EtatTechnique.NON_APPLICABLE,
        "delta": EtatTechnique.PARTIELLE,
    }
    # L'exception de beta n'a touché que beta, et son observation a été écartée (ADR-0060).
    assert raisons(resultat) == {
        (RaisonNonMenee.ERREUR_MODULE, "beta"),
        (RaisonNonMenee.FORMAT_PARTIEL, "delta"),
    }
    assert [o.identifiant for o in resultat.observations] == ["alpha/1", "alpha/2", "delta/1"]
    assert resultat.observations[0].valeur == "VKFT"
    assert resultat.observations[1].valeur == len(CONTENU)
    # Le constat d'alpha, puis celui de la règle du moteur appliquée à ses observations (ADR-0084).
    assert [(c.regle.identifiant, c.donnees) for c in resultat.constats] == [
        ("R-TEST-001", ("alpha/1", "alpha/2")),
        ("R-TEST-003", ("alpha/1",)),
    ]
    assert dict(resultat.constats[1].phrase.parametres) == {"debut": "alpha/1"}
    # Le texte affiché par alpha n'a pas atteint le protocole.
    assert not resultat.interrompue
    assert resultat.empreinte == hashlib.sha256(CONTENU).hexdigest()
    analyse_de(resultat)


@pytest.mark.exigence("ES-07")
def test_polyglotte_chaque_format_du_perimetre_analyse(descripteur: int) -> None:
    livres = (manifeste("alpha", ("jpeg", "pdf")), manifeste("delta", ("pdf",)))
    resultat = executer(descripteur, livres, commande=factice("polyglotte", mesure_couverture=True))
    assert [p.format for p in resultat.parties or ()] == ["jpeg", "zip", "pdf"]
    assert etats(resultat, 1) == {
        "alpha": EtatTechnique.APPLIQUEE,
        "delta": EtatTechnique.NON_APPLICABLE,
    }
    assert etats(resultat, 2) == {}  # hors périmètre : aucune technique
    assert etats(resultat, 3) == {
        "alpha": EtatTechnique.APPLIQUEE,
        "delta": EtatTechnique.PARTIELLE,
    }
    # Chaque module lit sa partie comme un fichier autonome ; la numérotation continue.
    valeurs = {(o.identifiant, o.partie): o.valeur for o in resultat.observations}
    assert valeurs == {
        ("alpha/1", 1): "VKFT",
        ("alpha/2", 1): 4,
        ("alpha/3", 3): CONTENU[104:108].decode("ascii"),
        ("alpha/4", 3): len(CONTENU) - 104,
        ("delta/1", 3): CONTENU[104:106].hex(),
    }
    assert (
        NonMenee(
            RaisonNonMenee.HORS_PERIMETRE, localisation=Localisation(octets=Plage(4, 100)), partie=2
        )
        in resultat.non_menees
    )
    # La plage relative à la partie 3 a été ramenée à une position dans le fichier.
    partielle = next(n for n in resultat.non_menees if n.module == "delta")
    assert partielle.localisation == Localisation(octets=Plage(105, 1))
    assert analyse_de(resultat).identification.octets_non_reconnus == ()
    # La règle du moteur ne vaut que pour la partie 1, où alpha a lu « VKFT ».
    assert [(c.regle.identifiant, c.partie) for c in resultat.constats] == [
        ("R-TEST-001", 1),
        ("R-TEST-003", 1),
        ("R-TEST-001", 3),
    ]


@pytest.mark.exigence("NF-10", "P-06")
def test_module_desactive_et_ceux_qui_le_requierent(descripteur: int) -> None:
    livres = (manifeste("alpha"), manifeste("beta"), manifeste("delta", requiert=("beta",)))
    resultat = executer(
        descripteur, livres, {"beta"}, commande=factice("modules", mesure_couverture=True)
    )
    assert etats(resultat) == {
        "alpha": EtatTechnique.APPLIQUEE,
        "beta": EtatTechnique.NON_MENEE,
        "delta": EtatTechnique.NON_MENEE,
    }
    assert raisons(resultat) == {
        (RaisonNonMenee.MODULE_DESACTIVE, "beta"),
        (RaisonNonMenee.MODULE_DESACTIVE, "delta"),
    }
    analyse_de(resultat)


def test_module_inconnu_a_desactiver(descripteur: int) -> None:
    with pytest.raises(ModuleInconnu):
        executer(descripteur, (manifeste("alpha"),), {"omega"})


@pytest.mark.parametrize("arret", ["epsilon", "eta"], ids=["sys.exit", "os._exit"])
@pytest.mark.exigence("F-82", "NF-08")
def test_arret_du_processus_pendant_un_module(descripteur: int, arret: str) -> None:
    livres = (manifeste("alpha"), manifeste(arret), manifeste("delta"))
    resultat = executer(descripteur, livres, commande=factice("modules"))
    # Le module terminé garde ses résultats ; les autres deviennent non menés.
    assert etats(resultat) == {
        "alpha": EtatTechnique.APPLIQUEE,
        arret: EtatTechnique.NON_MENEE,
        "delta": EtatTechnique.NON_MENEE,
    }
    assert raisons(resultat) == {
        (RaisonNonMenee.ARRET_PROCESSUS, arret),
        (RaisonNonMenee.ARRET_PROCESSUS, "delta"),
        (RaisonNonMenee.ARRET_PROCESSUS, None),
    }
    assert resultat.interrompue
    assert resultat.empreinte is None
    assert analyse_de(resultat).interrompue


@pytest.mark.exigence("NF-08")
def test_delai_depasse(descripteur: int) -> None:
    debut = time.monotonic()
    resultat = executer(
        descripteur, (manifeste("zeta"),), delai=DELAI_COURT, commande=factice("modules")
    )
    assert time.monotonic() - debut < DELAI_COURT + 10
    assert raisons(resultat) == {
        (RaisonNonMenee.DELAI_DEPASSE, "zeta"),
        (RaisonNonMenee.DELAI_DEPASSE, None),
    }
    analyse_de(resultat)


def test_configuration_trop_longue(descripteur: int, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(travail, "TAILLE_MAX_CONFIGURATION", 10)
    with pytest.raises(ValueError, match="configuration"):
        executer(descripteur, (manifeste("alpha"),))


# Processus de travail défaillant ou compromis


def test_factice_valide(descripteur: int) -> None:
    resultat = executer(
        descripteur,
        (manifeste("alpha"), manifeste("beta")),
        commande=factice("valide", mesure_couverture=True),
    )
    assert etats(resultat) == {
        "alpha": EtatTechnique.APPLIQUEE,
        "beta": EtatTechnique.NON_APPLICABLE,
    }
    assert resultat.isolation.manques == (ManqueIsolation.RESEAU,)
    assert resultat.empreinte == "0" * 64
    # Une non menée sans module porte sur le fichier entier : elle n'interrompt pas l'analyse.
    assert resultat.non_menees == (NonMenee(RaisonNonMenee.FICHIER_TRONQUE),)
    assert not resultat.interrompue
    analyse_de(resultat)


def test_factice_visualisation_seule_rend_le_module_partiel(descripteur: int) -> None:
    # Une visualisation est un résultat : avec une analyse non menée, le module est partiel
    # (ADR-0200).
    resultat = executer(
        descripteur,
        (manifeste("alpha"), manifeste("beta")),
        commande=factice("visualisation_partielle"),
    )
    assert etats(resultat)["alpha"] is EtatTechnique.PARTIELLE
    assert [(v.module, v.largeur, v.hauteur) for v in resultat.visualisations] == [("alpha", 1, 1)]
    assert analyse_de(resultat).rapport().visualisations == resultat.visualisations


@pytest.mark.exigence("ES-04")
def test_factice_visualisations_bornees_pour_tout_le_fichier(descripteur: int) -> None:
    # Au-delà de 16 visualisations, toutes parties confondues, les suivantes sont écartées et
    # leur module est partiel, au lieu d'un rapport refusé (ADR-0281, ERR-0015).
    resultat = executer(
        descripteur,
        (manifeste("alpha", ("jpeg", "pdf")),),
        commande=factice("visualisations_trop_nombreuses"),
    )
    assert [v.partie for v in resultat.visualisations] == [1] * 10 + [3] * 6
    assert len(resultat.visualisations) == NOMBRE_MAX_VISUALISATIONS
    assert {(t.module, t.partie): t.etat for t in resultat.couverture.techniques} == {
        ("alpha", 1): EtatTechnique.APPLIQUEE,
        ("alpha", 3): EtatTechnique.PARTIELLE,
    }
    limites = [n for n in resultat.non_menees if n.raison is RaisonNonMenee.LIMITE_DEPASSEE]
    assert limites == [NonMenee(RaisonNonMenee.LIMITE_DEPASSEE, "alpha", partie=3)]
    assert not resultat.interrompue
    assert analyse_de(resultat).rapport().visualisations == resultat.visualisations


def test_factice_polyglotte_valide(descripteur: int) -> None:
    resultat = executer(
        descripteur, (manifeste("alpha", ("jpeg", "pdf")),), commande=factice("polyglotte_valide")
    )
    assert {(t.module, t.partie): t.etat for t in resultat.couverture.techniques} == {
        ("alpha", 1): EtatTechnique.APPLIQUEE,
        ("alpha", 3): EtatTechnique.APPLIQUEE,
    }
    assert [o.partie for o in resultat.observations] == [3]
    assert {(n.raison, n.partie) for n in resultat.non_menees} == {
        (RaisonNonMenee.HORS_PERIMETRE, 2),
        (RaisonNonMenee.FORMAT_PARTIEL, 2),
    }
    analyse_de(resultat)


def test_factice_partie_tronquee(descripteur: int) -> None:
    livres = (manifeste("alpha"), manifeste("beta"))
    resultat = executer(descripteur, livres, commande=factice("partie_tronquee"))
    # Le principal déclare la partie tronquée non menée : rien ne vient du travail ici.
    assert resultat.non_menees == (
        NonMenee(
            RaisonNonMenee.FICHIER_TRONQUE,
            localisation=Localisation(octets=Plage(0, len(CONTENU))),
            partie=1,
        ),
    )
    assert not resultat.interrompue
    analyse_de(resultat)


def test_factice_aucun_format_reconnu(descripteur: int) -> None:
    resultat = executer(descripteur, (manifeste("alpha"),), commande=factice("identification_vide"))
    assert resultat.parties == ()
    assert resultat.couverture.techniques == ()
    assert resultat.non_menees == ()
    assert not resultat.interrompue


def test_factice_seulement_hors_perimetre(descripteur: int) -> None:
    resultat = executer(descripteur, (manifeste("alpha"),), commande=factice("hors_perimetre"))
    assert [p.format for p in resultat.parties or ()] == ["gif"]
    assert resultat.couverture.techniques == ()
    assert [n.raison for n in resultat.non_menees] == [RaisonNonMenee.HORS_PERIMETRE]


def test_factice_extraction_valide(descripteur: int) -> None:
    # ADR-0224 : la partie extraite est annoncée, puis analysée comme une partie.
    livres = (manifeste("alpha", extrait=("jpeg",)), manifeste("beta"))
    resultat = executer(
        descripteur, livres, commande=factice("extraction_valide", mesure_couverture=True)
    )
    assert [(p.rang, p.format, p.origine and p.origine.module) for p in resultat.extraites] == [
        (2, "jpeg", "alpha")
    ]
    assert {(t.module, t.partie): t.etat for t in resultat.couverture.techniques} == {
        ("alpha", 1): EtatTechnique.APPLIQUEE,
        ("beta", 1): EtatTechnique.NON_APPLICABLE,
        ("alpha", 2): EtatTechnique.NON_APPLICABLE,
        ("beta", 2): EtatTechnique.APPLIQUEE,
    }
    assert [(o.module, o.partie) for o in resultat.observations] == [("beta", 2)]
    assert analyse_de(resultat).identification.extraites == resultat.extraites


EXTRACTION_INVALIDE = [
    "extraction_double",
    "extraction_trop_tot",
    "extraction_apres_versions",
    "extraction_rangs",
    "extraction_contenant_absent",
    "extraction_module_inconnu",
    "extraction_sans_extrait",
    "extraction_apres_erreur",
    "extraction_non_applicable",
    "extraction_sans_ses_modules",
]


@pytest.mark.parametrize("scenario", EXTRACTION_INVALIDE)
def test_factice_extraction_refusee(descripteur: int, scenario: str) -> None:
    livres = (manifeste("alpha", extrait=("jpeg",)), manifeste("beta"))
    resultat = executer(descripteur, livres, commande=factice(scenario))
    assert NonMenee(RaisonNonMenee.MESSAGE_INVALIDE) in resultat.non_menees
    assert resultat.interrompue


MESSAGE_INVALIDE = [
    "sans_isolation",
    "sans_identification",
    "identification_double",
    "identification_rangs",
    "identification_hors_fichier",
    "partie_d_un_autre_module",
    "module_d_une_autre_partie",
    "non_menee_partie_inconnue",
    "hors_perimetre_par_le_travail",
    "json_invalide",
    "nan",
    "infini",
    "cle_double",
    "utf8_invalide",
    "pas_un_objet",
    "schema",
    "isolation_double",
    "module_inconnu",
    "identifiant_sans_prefixe",
    "identifiant_double",
    "modele",
    "constat_sans_donnee",
    "direction_interdite",
    "regle_inconnue",
    "regle_d_une_autre_version",
    "regle_d_un_autre_gabarit",
    "raison_reservee",
    "raison_reservee_fichier",
    "erreur_apres_resultats",
    "resultat_apres_erreur",
    "ordre_des_modules",
    "module_en_trop",
    "non_applicable_avec_resultat",
    "fin_trop_tot",
    "fin_sans_versions",
    "versions_double",
    "dependance_double",
    "dependance_non_declaree",
    "ligne_apres_fin",
    "ligne_coupee",
    "visualisation_falsifiee",
    "visualisation_d_un_autre_module",
]


@pytest.mark.parametrize(
    ("scenario", "raison"),
    [
        *((scenario, RaisonNonMenee.MESSAGE_INVALIDE) for scenario in MESSAGE_INVALIDE),
        ("ligne_trop_longue", RaisonNonMenee.MESSAGE_INVALIDE),
        ("sortie_trop_longue", RaisonNonMenee.MESSAGE_INVALIDE),
        ("rien", RaisonNonMenee.ARRET_PROCESSUS),
        ("code_non_nul", RaisonNonMenee.ARRET_PROCESSUS),
        ("ferme_trop_tot", RaisonNonMenee.ARRET_PROCESSUS),
        ("silence", RaisonNonMenee.DELAI_DEPASSE),
        ("silence_apres_identification", RaisonNonMenee.DELAI_DEPASSE),
        ("ferme_et_attend", RaisonNonMenee.DELAI_DEPASSE),
    ],
)
def test_factice_refuse(descripteur: int, scenario: str, raison: RaisonNonMenee) -> None:
    attente = {"silence", "silence_apres_identification", "ferme_et_attend"}
    resultat = executer(
        descripteur,
        (manifeste("alpha"), manifeste("beta")),
        delai=DELAI_COURT if scenario in attente else travail.DELAI,
        commande=factice(scenario),
    )
    assert NonMenee(raison) in resultat.non_menees
    assert {n.raison for n in resultat.non_menees} == {raison}
    assert resultat.interrompue
    assert resultat.empreinte is None
    if resultat.parties is None:
        # Arrêt avant l'identification : rien à analyser, la soumission refusera le fichier.
        assert resultat.couverture.techniques == ()
        return
    analyse = analyse_de(resultat)
    # Les modules inachevés n'ont aucun résultat : seul un module terminé en garde.
    termines = {
        t.module for t in analyse.couverture.techniques if t.etat is not EtatTechnique.NON_MENEE
    }
    assert {o.module for o in analyse.observations} <= termines


def test_isolation_inconnue_si_aucun_message(descripteur: int) -> None:
    resultat = executer(descripteur, (manifeste("alpha"),), commande=factice("rien"))
    assert resultat.isolation.niveau is NiveauIsolation.REDUITE
    assert set(resultat.isolation.manques) == set(ManqueIsolation)


# Cas que les processus de travail factices ne provoquent pas de façon sûre


def test_ecriture_dans_un_tube_ferme() -> None:
    flux = io.BytesIO()
    flux.close()
    travail._ecrire(flux, b"configuration")  # aucune exception : la lecture constatera l'arrêt


def test_processus_sans_tubes() -> None:
    sans_tubes = cast("subprocess.Popen[bytes]", SimpleNamespace(stdin=None, stdout=None))
    with pytest.raises(RuntimeError, match="tubes"):
        travail._Reception((), {}, 0).recevoir(sans_tubes, b"", 0.0)
