"""Index des décisions, des errata et des journaux : chaque fichier y figure (ERR-0017).

L'index des ADR avait cessé d'être tenu après ADR-0276 sans que rien ne le signale.
"""

import re
from pathlib import Path

import pytest

DOCS = Path(__file__).parent.parent / "docs"


def _liens(index: Path) -> list[str]:
    return re.findall(r"\]\(([^)/]+\.md)\)", index.read_text(encoding="utf-8"))


@pytest.mark.parametrize(
    ("dossier", "motif"),
    [("decisions", "ADR-*.md"), ("errata", "ERR-*.md"), ("journal", "*.md")],
    ids=["decisions", "errata", "journal"],
)
def test_chaque_fichier_est_a_l_index(dossier: str, motif: str) -> None:
    index = DOCS / dossier / "README.md"
    fichiers = {f.name for f in (DOCS / dossier).glob(motif)} - {"README.md", "gabarit.md"}
    assert fichiers - set(_liens(index)) == set()


def test_statut_des_decisions_a_l_index() -> None:
    """Le statut et la date de chaque ADR à l'index sont ceux de son fichier."""
    index = (DOCS / "decisions" / "README.md").read_text(encoding="utf-8")
    for ligne in index.splitlines():
        trouve = re.match(r"\| \[ADR-\d{4}\]\((ADR-[^)]+\.md)\) \| .+ \| (.+) \| (\S+) \|$", ligne)
        if trouve is None:
            continue
        texte = (DOCS / "decisions" / trouve.group(1)).read_text(encoding="utf-8")
        statut = re.search(r"^- \*\*Statut\*\* : (.+)$", texte, re.M)
        date = re.search(r"^- \*\*Date\*\* : (\S+)", texte, re.M)
        assert statut is not None, trouve.group(1)
        assert date is not None, trouve.group(1)
        assert (trouve.group(2), trouve.group(3)) == (statut.group(1), date.group(1)), ligne
