"""Trousse d'une séance du recueil d'avis de vérificateurs (T105, ADR-0290 à ADR-0293).

La trousse est ce que reçoit chaque participant : huit fichiers d'essai aux noms neutres, tirés
des données de test du dépôt ou signés ici (manifeste C2PA d'essai, ADR-0170), la liste de
confiance qui reconnaît l'autorité d'essai, la roue du prototype si elle est fournie, une notice
et les empreintes SHA-256 de tout ce qui précède. La grille de l'animateur, qui dit ce que
chaque fichier est, n'y figure pas : elle est dans ``docs/verification/recueil-d-avis/``.

Usage, depuis la racine du dépôt :

- ``python -m banc.recueil DOSSIER [--roue FICHIER.whl]`` : construit la trousse dans
  ``DOSSIER`` (absent ou vide), puis l'analyse et vérifie que chaque fichier porte les règles
  attendues par la grille ; échoue sinon.

Le certificat d'essai expire trente jours après la construction : la trousse est à reconstruire
pour une séance plus tardive.
"""

import argparse
import datetime as dt
import hashlib
import shutil
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from banc.c2pa_essai import ecrire_liste, signer
from voight_kampff.analyse import AnalyseRefusee, analyser

__all__ = [
    "DONNEES",
    "FICHIERS",
    "VALIDITE",
    "Fichier",
    "construire",
    "main",
    "notice",
    "verifier",
]

DONNEES = Path(__file__).parent.parent / "tests" / "donnees"
VALIDITE = dt.timedelta(days=30)
"""Durée de validité du certificat d'essai (``banc.c2pa_essai.autorite``)."""
SIGNEE = "ela/simple_92.jpg"
"""Image signée pour le fichier qui porte un manifeste C2PA d'essai."""


@dataclass(frozen=True)
class Fichier:
    """Un fichier de la trousse et ce que son analyse doit porter."""

    nom: str
    source: str | None
    """Chemin depuis ``tests/donnees`` ; ``None`` : signé à la construction (manifeste C2PA)."""
    portees: tuple[str, ...]
    """Règles que l'analyse doit porter."""
    absentes: tuple[str, ...] = ()
    """Règles que l'analyse ne doit pas porter."""


VERS_L_IA = ("R-C2PA-001", "R-DWTDCT-002", "R-EXIF-001", "R-XMP-001")

FICHIERS = (
    Fichier("f01.jpg", "equiperouge/er007-accuse.jpg", ("R-EXIF-001", "R-XMP-001", "R-EXIF-009")),
    Fichier("f02.jpg", None, ("R-C2PA-001", "R-C2PA-007")),
    Fichier("f03.png", "dwtdct/sdxl.png", ("R-DWTDCT-002",)),
    Fichier("f04.jpg", "equiperouge/er001-effacees.jpg", ("R-IMAGE-004",), VERS_L_IA),
    Fichier("f05.jpg", "ela/collage_60_92.jpg", ("R-DOUBLEJPEG-001",), VERS_L_IA),
    Fichier("f06.pdf", "revisions/signe_modifie.pdf", ("R-REVISIONSPDF-003",)),
    Fichier("f07.docx", "caracteres/texte.docx", ("R-CARACTERES-002", "R-CARACTERES-013")),
    Fichier("f08.jpg", "equiperouge/er007-temoin.jpg", (), VERS_L_IA),
)
"""Fichiers de la trousse, dans l'ordre de la séance ; leur grille est dans ``seance.md``."""


def notice(construite: dt.date, roue: str | None) -> str:
    """Notice du participant, ``LISEZ-MOI.txt``."""
    installation = (
        f"  python -m pip install roue/{roue}"
        if roue is not None
        else "  python -m pip install <roue du prototype, remise avec la trousse>"
    )
    limite = (construite + VALIDITE).isoformat()
    return f"""\
Trousse de la séance de recueil d'avis — Voight-Kampff, prototype
=================================================================

Construite le {construite.isoformat()} ; à employer au plus tard le {limite} (un certificat
d'essai de la trousse expire ensuite).

Contenu
-------

fichiers/       huit fichiers d'essai, f01 à f08, préparés pour la séance.
confiance/      liste de confiance C2PA de la séance : elle ne reconnaît qu'une autorité
                d'essai, créée pour cette trousse.
roue/           le prototype, à installer (s'il n'est pas remis à part).
EMPREINTES.txt  empreinte SHA-256 de chaque fichier de la trousse.

Installation (Python 3.12 ou plus récent), dans un dossier de votre choix
-------------------------------------------------------------------------

  python -m venv vk-essai
  (Linux, macOS)  . vk-essai/bin/activate
  (Windows)       vk-essai\\Scripts\\activate
{installation}
  vk --version

L'installation télécharge les bibliothèques du prototype depuis PyPI. L'analyse, ensuite, se
fait sur votre poste, sans rien envoyer.

Pendant la séance
-----------------

L'animateur vous dira quels fichiers analyser, et dans quel ordre. Chaque analyse se lance
ainsi, depuis ce dossier :

  vk --confiance confiance --rapport rapports fichiers/f01.jpg

Le résumé s'affiche au terminal ; le rapport HTML et le rapport JSON sont écrits dans le
dossier rapports. « vk --help » donne toutes les options ; « vk --mentions » les mentions
d'usage et d'avertissement.

Ces fichiers ont été préparés pour la séance : ils ne viennent d'aucune affaire réelle. Si
vous analysez l'un de vos propres fichiers, ni lui ni son rapport ne seront demandés ni
gardés par l'animateur.

Après la séance, vous pouvez supprimer ce dossier et l'environnement vk-essai.
"""


def _empreintes(dossier: Path) -> str:
    lignes = []
    for chemin in sorted(dossier.rglob("*")):
        if chemin.is_file() and chemin.name != "EMPREINTES.txt":
            empreinte = hashlib.sha256(chemin.read_bytes()).hexdigest()
            lignes.append(f"{empreinte}  {chemin.relative_to(dossier).as_posix()}\n")
    return "".join(lignes)


def construire(dossier: Path, roue: Path | None = None, *, jour: dt.date | None = None) -> None:
    """Écrit la trousse dans ``dossier``, absent ou vide ; lève ``FileExistsError`` sinon."""
    if dossier.exists() and any(dossier.iterdir()):
        raise FileExistsError(f"{dossier} n'est pas vide")
    fichiers = dossier / "fichiers"
    fichiers.mkdir(parents=True)
    ecrire_liste(dossier / "confiance")
    for fichier in FICHIERS:
        if fichier.source is None:
            contenu = signer("jpeg", contenu=(DONNEES / SIGNEE).read_bytes())
        else:
            contenu = (DONNEES / fichier.source).read_bytes()
        (fichiers / fichier.nom).write_bytes(contenu)
    if roue is not None:
        (dossier / "roue").mkdir()
        shutil.copyfile(roue, dossier / "roue" / roue.name)
    construite = dt.datetime.now(dt.UTC).date() if jour is None else jour
    texte = notice(construite, None if roue is None else roue.name)
    (dossier / "LISEZ-MOI.txt").write_text(texte, encoding="utf-8")
    (dossier / "EMPREINTES.txt").write_text(_empreintes(dossier), encoding="utf-8")


def verifier(dossier: Path) -> list[str]:
    """Analyse chaque fichier de la trousse avec sa liste de confiance ; écarts à la grille."""
    problemes = []
    attendu = _empreintes(dossier)
    if (dossier / "EMPREINTES.txt").read_text(encoding="utf-8") != attendu:
        problemes.append("EMPREINTES.txt ne correspond pas aux fichiers de la trousse")
    for fichier in FICHIERS:
        chemin = dossier / "fichiers" / fichier.nom
        try:
            analyse = analyser(chemin, confiance=dossier / "confiance")
        except AnalyseRefusee as refus:
            problemes.append(f"{fichier.nom} : refusé ({refus})")
            continue
        vues = {constat.regle.identifiant for constat in analyse.constats}
        manquantes = sorted(set(fichier.portees) - vues)
        en_trop = sorted(set(fichier.absentes) & vues)
        if manquantes:
            problemes.append(f"{fichier.nom} : règles attendues absentes : {', '.join(manquantes)}")
        if en_trop:
            problemes.append(f"{fichier.nom} : règles inattendues : {', '.join(en_trop)}")
    return problemes


def main(argv: Sequence[str] | None = None) -> int:
    analyseur = argparse.ArgumentParser(
        prog="python -m banc.recueil",
        description="Trousse d'une séance du recueil d'avis (T105, ADR-0293).",
    )
    analyseur.add_argument("dossier", type=Path, help="dossier de la trousse, absent ou vide")
    analyseur.add_argument(
        "--roue", type=Path, metavar="FICHIER.whl", help="roue du prototype, copiée dans la trousse"
    )
    arguments = analyseur.parse_args(argv)
    if arguments.roue is not None and not arguments.roue.is_file():
        print(f"recueil : roue introuvable : {arguments.roue}", file=sys.stderr)
        return 2
    try:
        construire(arguments.dossier, arguments.roue)
    except FileExistsError as erreur:
        print(f"recueil : {erreur}", file=sys.stderr)
        return 2
    problemes = verifier(arguments.dossier)
    for probleme in problemes:
        print(f"recueil : {probleme}", file=sys.stderr)
    if problemes:
        return 1
    print(f"recueil : trousse construite et vérifiée dans {arguments.dossier}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
