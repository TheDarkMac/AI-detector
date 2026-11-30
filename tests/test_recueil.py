"""Recueil d'avis de vérificateurs : trousse de séance et documents (T105, ADR-0290 à ADR-0293).

La trousse est construite et analysée comme pour une séance : chaque fichier porte les règles
que la grille de l'animateur lui prête. Les documents du protocole sont liés entre eux, la
grille cite chaque fichier et chacune de ses règles, et aucun compte rendu publié ne porte
d'adresse électronique, de numéro de téléphone ou de profil hors de ceux d'ADR-0009 (ADR-0292).
"""

import datetime as dt
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import banc.recueil
from banc.recueil import FICHIERS, VALIDITE, construire, main, notice, verifier

RACINE = Path(__file__).parent.parent
PROTOCOLE = RACINE / "docs" / "verification" / "recueil-d-avis"
DOCUMENTS = ("README.md", "consentement.md", "seance.md", "questionnaire.md", "gabarit.md")
PROFILS = ("journaliste", "vérificateur de faits", "juriste ou enquêteur")
ROUE = "voight_kampff_forensics-0.0.0-py3-none-any.whl"


@pytest.fixture(scope="module")
def trousse(tmp_path_factory: pytest.TempPathFactory) -> Path:
    racine = tmp_path_factory.mktemp("recueil")
    roue = racine / ROUE
    roue.write_bytes(b"roue d'essai")
    dossier = racine / "trousse"
    assert main([str(dossier), "--roue", str(roue)]) == 0
    return dossier


def test_trousse_construite(trousse: Path) -> None:
    noms = sorted(p.name for p in (trousse / "fichiers").iterdir())
    assert noms == sorted(f.nom for f in FICHIERS)
    assert all(re.fullmatch(r"f0[1-8]\.(jpg|png|pdf|docx)", nom) for nom in noms)
    assert (trousse / "roue" / ROUE).read_bytes() == b"roue d'essai"
    assert {p.name for p in (trousse / "confiance").iterdir()} == {
        "confiance.toml",
        "signataires.pem",
    }
    for fichier in FICHIERS:
        if fichier.source is not None:
            source = (banc.recueil.DONNEES / fichier.source).read_bytes()
            assert (trousse / "fichiers" / fichier.nom).read_bytes() == source


def test_empreintes(trousse: Path) -> None:
    lignes = (trousse / "EMPREINTES.txt").read_text(encoding="utf-8").splitlines()
    chemins = {ligne.split("  ", 1)[1] for ligne in lignes}
    assert "LISEZ-MOI.txt" in chemins
    assert f"roue/{ROUE}" in chemins
    assert "EMPREINTES.txt" not in chemins
    for ligne in lignes:
        empreinte, chemin = ligne.split("  ", 1)
        assert hashlib.sha256((trousse / chemin).read_bytes()).hexdigest() == empreinte


def test_notice(trousse: Path) -> None:
    texte = (trousse / "LISEZ-MOI.txt").read_text(encoding="utf-8")
    construite = re.search(r"Construite le (\d{4}-\d\d-\d\d)", texte)
    assert construite is not None
    limite = dt.date.fromisoformat(construite.group(1)) + VALIDITE
    assert f"au plus tard le {limite.isoformat()}" in texte
    assert f"python -m pip install roue/{ROUE}" in texte
    assert "vk --confiance confiance --rapport rapports fichiers/f01.jpg" in texte
    sans_roue = notice(dt.date(2026, 12, 1), None)
    assert "au plus tard le 2026-12-31" in sans_roue
    assert "<roue du prototype, remise avec la trousse>" in sans_roue
    # La notice ne dit pas ce que sont les fichiers : la grille reste à l'animateur.
    for mot in ("généré", "retouch", "C2PA d'essai", "Midjourney", "SDXL"):
        assert mot not in texte


def test_dossier_non_vide_refuse(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    (tmp_path / "autre").write_text("x", encoding="utf-8")
    with pytest.raises(FileExistsError):
        construire(tmp_path)
    assert main([str(tmp_path)]) == 2
    assert "n'est pas vide" in capsys.readouterr().err


def test_roue_introuvable(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main([str(tmp_path / "t"), "--roue", str(tmp_path / "absente.whl")]) == 2
    assert "roue introuvable" in capsys.readouterr().err
    assert not (tmp_path / "t").exists()


def test_module_lance_par_python_m(tmp_path: Path) -> None:
    (tmp_path / "autre").write_text("x", encoding="utf-8")
    fini = subprocess.run(
        [sys.executable, "-m", "banc.recueil", str(tmp_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=RACINE,
        env=os.environ | {"PYTHONUTF8": "1"},
        check=False,
    )
    assert fini.returncode == 2
    assert fini.stderr.startswith("recueil : ")


def test_ecarts_signales(trousse: Path, tmp_path: Path) -> None:
    copie = tmp_path / "copie"
    shutil.copytree(trousse, copie)
    fichiers = copie / "fichiers"
    # f08 (sans constat vers l'IA) reçoit le contenu de f01 ; f01 celui de f08 ; f07 est vidé.
    f01, f08 = (fichiers / "f01.jpg").read_bytes(), (fichiers / "f08.jpg").read_bytes()
    (fichiers / "f01.jpg").write_bytes(f08)
    (fichiers / "f08.jpg").write_bytes(f01)
    (fichiers / "f07.docx").write_bytes(b"")
    problemes = verifier(copie)
    assert problemes[0] == "EMPREINTES.txt ne correspond pas aux fichiers de la trousse"
    assert any(p.startswith("f01.jpg : règles attendues absentes : R-EXIF-001") for p in problemes)
    assert any(p.startswith("f08.jpg : règles inattendues : R-EXIF-001") for p in problemes)
    assert any(p.startswith("f07.docx : refusé") for p in problemes)


def test_main_echoue_sur_un_ecart(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(banc.recueil, "verifier", lambda dossier: ["f01.jpg : écart"])
    assert main([str(tmp_path / "t")]) == 1
    assert "recueil : f01.jpg : écart" in capsys.readouterr().err


# Documents du protocole


def test_documents_lies() -> None:
    sommaire = (PROTOCOLE / "README.md").read_text(encoding="utf-8")
    for nom in DOCUMENTS[1:]:
        assert (PROTOCOLE / nom).is_file(), nom
        assert f"]({nom})" in sommaire, nom
    assert "](avis/README.md)" in sommaire


def test_grille_de_l_animateur() -> None:
    grille = (PROTOCOLE / "seance.md").read_text(encoding="utf-8")
    for fichier in FICHIERS:
        ligne = next(
            (ligne for ligne in grille.splitlines() if ligne.startswith(f"| `{fichier.nom}` |")),
            None,
        )
        assert ligne is not None, fichier.nom
        assert (fichier.source or "signé à la construction") in ligne, fichier.nom
        for regle in fichier.portees:
            assert regle in ligne, (fichier.nom, regle)


def test_profils_du_gabarit() -> None:
    gabarit = (PROTOCOLE / "gabarit.md").read_text(encoding="utf-8")
    for profil in PROFILS:
        assert profil in gabarit


def test_comptes_rendus_minimaux() -> None:
    """Chaque compte rendu publié est anonymisé (ADR-0292)."""
    for chemin in sorted((PROTOCOLE / "avis").glob("*.md")):
        if chemin.name == "README.md":
            continue
        assert re.fullmatch(r"V-\d\d\.md", chemin.name), chemin.name
        texte = chemin.read_text(encoding="utf-8")
        assert not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", texte), chemin.name
        assert not re.search(r"(?:\+|\b0)\d(?:[ .-]?\d){8,}", texte), chemin.name
        profil = re.search(r"^- \*\*Profil\*\* : (.+)$", texte, re.MULTILINE)
        assert profil is not None, chemin.name
        assert profil.group(1) in PROFILS, chemin.name
        sommaire = (PROTOCOLE / "avis" / "README.md").read_text(encoding="utf-8")
        assert f"]({chemin.name})" in sommaire, chemin.name
