"""Documentation utilisateur, mentions d'avertissement et aide de la ligne de commande (T103,
livrables 3 et 6, ADR-0286 à ADR-0289).

Le guide de ``docs/utilisateur/`` reprend mot pour mot ce que l'outil affiche (mentions, énoncé
de la conservation, codes de sortie, glossaire du rapport, motifs de refus, raisons des analyses
non menées) : ces tests les tiennent d'accord. Chaque option citée par le guide existe, et chaque
option de l'outil y est décrite.
"""

import argparse
import re
from pathlib import Path

import pytest

from voight_kampff.analyse import _MESSAGES
from voight_kampff.cli import construire_analyseur, main
from voight_kampff.rapport._presentation import textes
from voight_kampff.rapport.export import exporter_html

_RACINE = Path(__file__).resolve().parent.parent
_GUIDE = _RACINE / "docs" / "utilisateur"
_PAGES = sorted(_GUIDE.glob("*.md"))
# Options d'autres commandes que cite le guide : uv (installation).
_ETRANGERES = {"--locked"}


def _lire(nom: str) -> str:
    return (_GUIDE / nom).read_text(encoding="utf-8")


def _mentions() -> list[str]:
    paragraphes: list[str] = textes()["mentions"]["enonce"]
    return paragraphes


def _options() -> set[str]:
    return {o for action in construire_analyseur()._actions for o in action.option_strings}


# Mentions d'usage et d'avertissement (livrable 6, ADR-0287, ADR-0288)


@pytest.mark.exigence("NF-14")
def test_mentions_affichees(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["--mentions"]) == 0
    assert capsys.readouterr().out.splitlines() == _mentions()


@pytest.mark.parametrize(
    "autres",
    [["x.pdf"], ["--texte"], ["--conservation"], ["--rapport", "r"], ["--fiche", "exif"]],
    ids=["fichier", "texte", "conservation", "rapport", "fiche"],
)
def test_mentions_s_emploient_seules(autres: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as sortie:
        main(["--mentions", *autres])
    assert sortie.value.code == 2
    erreur = capsys.readouterr().err
    assert "s'emploie seule" in erreur
    assert "voight-kampff : erreur : " in erreur


@pytest.mark.exigence("NF-14")
def test_mentions_disent_ce_que_le_cahier_demande() -> None:
    """Ne pas fonder seul une accusation (ADR-0009), pas un détecteur d'IA (ADR-0008), contenus
    déclarés seulement (RR-04), ce qui se fabrique (T102), responsabilité par la licence."""
    tout = " ".join(_mentions())
    for attendu in (
        "Ce n'est pas un détecteur d'IA",
        "ne délivre aucun verdict",
        "ne fondez pas sur ce seul rapport une accusation",
        "L'absence de constat ne prouve rien",
        "dont les marques ont été retirées",
        "le filigrane public dwtDct",
        "un certificat de sa fabrication",
        "indice fort d'authenticité",
        "recherche d'antériorité, que l'outil ne fait pas",
        "RGPD",
        "conteneur ou une machine virtuelle",
        "licence Apache-2.0 (sections 7 et 8)",
        "n'est pas un avis juridique",
    ):
        assert attendu in tout


def test_mentions_resument_la_licence_livree() -> None:
    licence = (_RACINE / "LICENSE").read_text(encoding="utf-8")
    assert "7. Disclaimer of Warranty." in licence
    assert "8. Limitation of Liability." in licence
    assert '"AS IS" BASIS' in licence


def test_page_des_mentions_les_reprend_mot_pour_mot() -> None:
    page = _lire("mentions.md")
    # Une adresse s'écrit entre chevrons dans la page (lint Markdown) : retirés pour comparer.
    corps = re.sub(r"<(https://[^>]+)>", r"\1", page)
    assert page.startswith("# Mentions d'usage et d'avertissement\n")
    assert _mentions()[0] == "Mentions d'usage et d'avertissement de Voight-Kampff."
    for paragraphe in _mentions()[1:]:
        assert f"\n{paragraphe}\n" in corps


@pytest.mark.exigence("NF-14")
def test_avertissement_du_rapport_renvoie_aux_mentions(capsys: pytest.CaptureFixture[str]) -> None:
    avertissement = textes()["avertissement"]
    assert any("Ne fondez pas une accusation sur ce seul rapport" in p for p in avertissement)
    assert avertissement[-1] == "Mentions d'usage et d'avertissement complètes : vk --mentions."


@pytest.mark.exigence("NF-14")
def test_avertissement_au_rapport_html_et_au_terminal(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    from conftest import construire_rapport
    from test_rapport import analyse_de

    document = exporter_html(analyse_de(construire_rapport()))
    for paragraphe in textes()["avertissement"]:
        assert f"<p>{paragraphe.replace("'", '&#x27;')}</p>" in document
    fichier = tmp_path / "texte.txt"
    fichier.write_text("Un texte ordinaire.\n", encoding="utf-8")
    assert main([str(fichier)]) == 0
    sortie = capsys.readouterr().out.splitlines()
    for paragraphe in textes()["avertissement"]:
        assert paragraphe in sortie


# Aide de la ligne de commande (ADR-0289)


def _aide(capsys: pytest.CaptureFixture[str]) -> str:
    with pytest.raises(SystemExit) as sortie:
        main(["--help"])
    assert sortie.value.code == 0
    return capsys.readouterr().out


def test_aide_en_francais(capsys: pytest.CaptureFixture[str]) -> None:
    aide = _aide(capsys)
    assert aide.startswith("utilisation : voight-kampff ")
    assert "\narguments :\n" in aide
    assert "\noptions :\n" in aide
    assert "affiche cette aide et s'arrête" in aide
    assert "affiche la version de l'outil et s'arrête" in aide
    for anglais in ("usage:", "positional arguments", "show this help", "show program's"):
        assert anglais not in aide


def test_aide_donne_les_codes_de_sortie(capsys: pytest.CaptureFixture[str]) -> None:
    aide = _aide(capsys)
    epilogue = textes()["aide"]["epilogue"]
    assert aide.rstrip("\n").endswith("\n".join(epilogue))
    # Écrit tel quel, sans être recoupé : chaque ligne tient dans un terminal de 80 colonnes.
    assert all(len(ligne) < 80 for ligne in epilogue)
    assert "vk --mentions" in "\n".join(epilogue)


def test_erreur_de_syntaxe_prefixee_en_francais(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as sortie:
        main(["--fiche"])
    assert sortie.value.code == 2
    erreur = capsys.readouterr().err
    assert erreur.startswith("utilisation : voight-kampff ")
    # Le message lui-même est celui d'argparse, en anglais (ADR-0289).
    assert erreur.endswith("voight-kampff : erreur : argument --fiche: expected one argument\n")


def test_aide_sans_argument(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    assert capsys.readouterr().out.startswith("utilisation : voight-kampff ")


# Guide de l'utilisateur (livrable 3, ADR-0286)


def test_pages_du_guide() -> None:
    noms = {page.name for page in _PAGES}
    assert noms == {
        "README.md",
        "mentions.md",
        "utiliser-l-outil.md",
        "lire-un-rapport.md",
        "ce-que-l-outil-ne-peut-pas-affirmer.md",
        "donnees-et-traces.md",
        "glossaire.md",
    }
    sommaire = _lire("README.md")
    for nom in noms - {"README.md"}:
        assert f"]({nom})" in sommaire


@pytest.mark.parametrize("page", _PAGES, ids=[page.name for page in _PAGES])
def test_liens_relatifs_du_guide(page: Path) -> None:
    for cible in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", page.read_text(encoding="utf-8")):
        if not cible.startswith("https://"):
            assert (page.parent / cible).exists(), cible


@pytest.mark.exigence("NF-11")
def test_options_citees_existent() -> None:
    connues = _options() | _ETRANGERES
    for page in _PAGES:
        for option in re.findall(r"(?<![\w-])--[a-z][a-z-]*", page.read_text(encoding="utf-8")):
            assert option in connues, f"{page.name} : {option}"


@pytest.mark.exigence("NF-11")
def test_chaque_option_est_decrite() -> None:
    page = _lire("utiliser-l-outil.md")
    actions = construire_analyseur()._actions
    for action in actions:
        if action.option_strings:
            assert any(f"`{o}" in page for o in action.option_strings), action.option_strings
    assert "`FICHIER...`" in page
    assert not any(isinstance(a, argparse._SubParsersAction) for a in actions)


def test_guide_reprend_les_codes_de_sortie() -> None:
    bloc = "```text\n" + "\n".join(textes()["aide"]["epilogue"][:10]) + "\n```"
    assert bloc in _lire("utiliser-l-outil.md")
    assert textes()["aide"]["epilogue"][10] == ""


@pytest.mark.parametrize("motif", list(_MESSAGES), ids=[m.value for m in _MESSAGES])
def test_guide_reprend_chaque_motif_de_refus(motif: object) -> None:
    message = _MESSAGES[motif]  # type: ignore[index]
    assert f"| {message} |" in _lire("utiliser-l-outil.md")


@pytest.mark.exigence("NF-11")
def test_guide_reprend_chaque_raison_d_analyse_non_menee() -> None:
    page = _lire("lire-un-rapport.md")
    for raison in textes()["raisons"].values():
        assert f"| {raison} |" in page


def test_guide_reprend_chaque_restriction_manquante() -> None:
    page = _lire("utiliser-l-outil.md")
    for manque in textes()["manques"].values():
        assert f"- {manque} ;" in page or f"- {manque}." in page


@pytest.mark.exigence("NF-05")
def test_guide_reprend_l_enonce_de_la_conservation() -> None:
    page = _lire("donnees-et-traces.md")
    for paragraphe in textes()["conservation"]["donnees"]["enonce"][1:]:
        assert f"> {paragraphe}\n" in page


@pytest.mark.exigence("NF-11")
def test_glossaire_reprend_celui_du_rapport() -> None:
    page = _lire("glossaire.md")
    for terme, definition in textes()["glossaire"].values():
        assert f"| {terme} | {definition} |" in page


@pytest.mark.exigence("NF-14")
@pytest.mark.parametrize(
    "document",
    [*_PAGES, _RACINE / "README.md"],
    ids=[*(page.name for page in _PAGES), "README du dépôt"],
)
def test_documentation_sans_promesse(document: Path) -> None:
    """NF-14 : aucun texte de la documentation ne promet une détection certaine."""
    texte = document.read_text(encoding="utf-8").lower()
    for interdit in (
        "est généré",
        "a été généré par",
        "est authentique",
        "est un faux",
        "certain que",
        "détecte l'ia",
        "détecte les images générées",
        "fiable à",
        "garantit que",
    ):
        assert interdit not in texte
