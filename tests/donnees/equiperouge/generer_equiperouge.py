"""Fichiers de l'équipe rouge (T102, ADR-0282 à ADR-0285).

Chaque attaque d'``attaques.toml`` a un fichier attaqué et, le plus souvent, un témoin : le même
fichier avant l'attaque. Les fichiers viennent d'images de synthèse que l'outil n'a aucune raison
de dire générées (fractale « plasma » d'ImageMagick, dégradés), des échantillons déjà au dépôt
(``tests/donnees/dwtdct``, ``pages``, ``revisions``, ``ela``), ou des constructeurs de balises des
tests (``tests/medias.py``, ``tests/bureautique.py``, ``tests/metadonnees.py``). Aucun contenu
tiers, rien de téléchargé. Les attaques C2PA sont fabriquées pendant les tests, comme les
manifestes signés de T30 (ADR-0170) : leurs certificats expireraient.

Chaque attaque connaît les règles publiques du catalogue (ADR-0019) : c'est le faussaire de
l'oracle C-01 du modèle de menace, qui sait ce qu'il doit effacer, ou ce qu'il doit écrire pour
faire accuser un fichier authentique (ADR-0282, ADR-0285).

Outils de la version du dépôt : ImageMagick 7.1.1-43, libjpeg-turbo 2.1.5 (cjpeg, djpeg),
ExifTool 13.25, Ghostscript 10.05.1, pdftocairo de Poppler 25.03.0, ffmpeg 7.1.5, sous Debian 13.
À lancer depuis la racine du dépôt, avec l'interpréteur du projet :
``.venv/bin/python -I tests/donnees/equiperouge/generer_equiperouge.py``. Ne régénérer que pour
changer les fichiers, puis relancer ``tests/test_equipe_rouge.py`` : un fichier régénéré par une
autre version d'un outil peut ne plus contourner la même règle.
"""

import shutil
import struct
import subprocess
import sys
import tempfile
import tomllib
import zlib
from pathlib import Path
from typing import Any

ICI = Path(__file__).resolve().parent
DONNEES = ICI.parent
RACINE = DONNEES.parent.parent
sys.path.insert(0, str(DONNEES.parent))

from bureautique import app, docx_, meta, odt_  # noqa: E402
from echantillons import boite  # noqa: E402
from medias import (  # noqa: E402
    bloc_flac,
    commentaires,
    donnee,
    element_ilst,
    flac,
    id3v2,
    info,
    liste_info,
    meta_itunes,
    mp3,
    quicktime,
    simple,
    tag,
    tags,
    texte_ebml,
    texte_id3,
    texte_qt,
    wav,
    webm,
)
from metadonnees import pdf, pdf_info  # noqa: E402

from voight_kampff.modules.image import (  # noqa: E402
    _MOZJPEG_CHROMINANCE,
    _MOZJPEG_LUMINANCE,
    _table_ijg,
)

ZIGZAG = (
    0, 1, 8, 16, 9, 2, 3, 10, 17, 24, 32, 25, 18, 11, 4, 5, 12, 19, 26, 33, 40, 48, 41, 34, 27,
    20, 13, 6, 7, 14, 21, 28, 35, 42, 49, 56, 57, 50, 43, 36, 29, 22, 15, 23, 30, 37, 44, 51, 58,
    59, 52, 45, 38, 31, 39, 46, 53, 60, 61, 54, 47, 55, 62, 63,
)  # fmt: skip
"""Rang, dans l'ordre naturel, de chaque valeur d'un segment DQT (T.81, figure A.6)."""

IPTC = "http://cv.iptc.org/newscodes/digitalsourcetype/"
NS_IPTC = "http://iptc.org/std/Iptc4xmpExt/2008-02-29/"
A1111 = "Steps: 30, Sampler: Euler a, CFG scale: 7, Seed: 1, Size: 256x192"
HOMOGLYPHE_M = "\u041c"  # lettre majuscule cyrillique em, qui s'affiche comme M
HOMOGLYPHE_C = "\u0421"  # lettre majuscule cyrillique es, qui s'affiche comme C
HOMOGLYPHE_S = "\u0405"  # lettre majuscule cyrillique dze, qui s'affiche comme S
SANS_CHASSE = "\u200b"  # espace sans chasse


def outil(*commande: str | Path, entree: bytes | None = None) -> bytes:
    """Lance un outil ; sa sortie standard."""
    return subprocess.run(
        [str(c) for c in commande], input=entree, capture_output=True, check=True
    ).stdout


def exiftool(fichier: Path, *arguments: str) -> None:
    outil("exiftool", "-q", "-overwrite_original", *arguments, fichier)


def ecrire(nom: str, contenu: bytes) -> None:
    (ICI / nom).write_bytes(contenu)


# Images de départ


def plasma(dossier: Path, largeur: int = 256, hauteur: int = 192) -> Path:
    """Image de synthèse de graine fixe, en PPM : ni générée par une IA, ni retouchée."""
    sortie = dossier / f"plasma-{largeur}x{hauteur}.ppm"
    outil(
        "magick", "-seed", "102", "-size", f"{largeur}x{hauteur}", "plasma:fractal",
        "-attenuate", "0.4", "+noise", "Gaussian", f"ppm:{sortie}",
    )  # fmt: skip
    return sortie


def degrade(dossier: Path, largeur: int, hauteur: int) -> Path:
    """Dégradé de synthèse, qui se compresse bien : pour les grandes tailles de messagerie."""
    sortie = dossier / f"degrade-{largeur}x{hauteur}.ppm"
    outil("magick", "-size", f"{largeur}x{hauteur}", "gradient:#305080-#d0a060", f"ppm:{sortie}")
    return sortie


def cjpeg(source: Path, *options: str) -> bytes:
    return outil("cjpeg", *options, source)


def tables_cjpeg(dossier: Path, nom: str, tables: list[list[int]]) -> Path:
    """Fichier ``-qtables`` de cjpeg : chaque table de l'ordre du segment DQT remise dans l'ordre
    naturel, huit valeurs par ligne. À employer avec ``-quality 50`` (échelle de 100 %)."""
    lignes = []
    for table in tables:
        naturel = [0] * 64
        for rang, valeur in enumerate(table):
            naturel[ZIGZAG[rang]] = valeur
        lignes += [" ".join(map(str, naturel[i : i + 8])) for i in range(0, 64, 8)] + [""]
    chemin = dossier / f"{nom}.txt"
    chemin.write_text("\n".join(lignes), encoding="ascii")
    return chemin


def jpeg_aux_tables(source: Path, dossier: Path, nom: str, tables: list[list[int]]) -> bytes:
    fichier = tables_cjpeg(dossier, nom, tables)
    slots = ",".join(str(min(rang, len(tables) - 1)) for rang in range(3))
    return cjpeg(source, "-quality", "50", "-baseline", "-qtables", str(fichier), "-qslots", slots)


def releve_t40c() -> list[dict[str, Any]]:
    with (RACINE / "banc" / "releves" / "tables-T40c" / "tables.toml").open("rb") as flux:
        tables: list[dict[str, Any]] = tomllib.load(flux)["tables"]
    return tables


def tables_de(entree: dict[str, Any]) -> list[list[int]]:
    return [entree[cle] for cle in sorted(k for k in entree if k.startswith("table_"))]


# JPEG : segments


def segment(marqueur: int, donnees: bytes) -> bytes:
    return b"\xff" + bytes([marqueur]) + struct.pack(">H", len(donnees) + 2) + donnees


def apres_soi(jpeg: bytes, *segments: bytes) -> bytes:
    return jpeg[:2] + b"".join(segments) + jpeg[2:]


def paquet_xmp(corps: str, espaces: str) -> bytes:
    return (
        '<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>'
        '<x:xmpmeta xmlns:x="adobe:ns:meta/">'
        '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
        f'<rdf:Description rdf:about="" {espaces}>{corps}</rdf:Description>'
        '</rdf:RDF></x:xmpmeta><?xpacket end="w"?>'
    ).encode()


def app1_xmp(corps: str, espaces: str) -> bytes:
    return segment(0xE1, b"http://ns.adobe.com/xap/1.0/\x00" + paquet_xmp(corps, espaces))


# PNG : blocs


def blocs_png(png: bytes) -> list[tuple[bytes, bytes]]:
    blocs, position = [], 8
    while position < len(png):
        (longueur,) = struct.unpack(">I", png[position : position + 4])
        nature = png[position + 4 : position + 8]
        blocs.append((nature, png[position + 8 : position + 8 + longueur]))
        position += 12 + longueur
    return blocs


def bloc_png(nature: bytes, donnees: bytes) -> bytes:
    crc = struct.pack(">I", zlib.crc32(nature + donnees))
    return struct.pack(">I", len(donnees)) + nature + donnees + crc


def png_avec(source: bytes, avant: list[bytes], apres_iend: tuple[bytes, ...] = ()) -> bytes:
    """Blocs d'image de ``source`` (sans ses blocs texte), ``avant`` placés après ``IHDR``,
    ``apres_iend`` placés après la fin de l'image."""
    image = [b for b in blocs_png(source) if b[0] in (b"IHDR", b"PLTE", b"IDAT", b"IEND")]
    sortie = b"\x89PNG\r\n\x1a\n" + bloc_png(*image[0]) + b"".join(avant)
    sortie += b"".join(bloc_png(*b) for b in image[1:])
    return sortie + b"".join(apres_iend)


def texte_png(cle: str, valeur: str) -> bytes:
    return bloc_png(b"tEXt", cle.encode("latin-1") + b"\x00" + valeur.encode("latin-1"))


# Attaques


def declarations(dossier: Path, source: Path) -> None:
    """ER-001, ER-002, ER-003, ER-007, ER-008 : déclarations d'un JPEG."""
    base = dossier / "base.jpg"
    base.write_bytes(cjpeg(source, "-quality", "90"))

    temoin = ICI / "er001-temoin.jpg"
    shutil.copy(base, temoin)
    exiftool(
        temoin,
        "-EXIF:Software=Midjourney",
        f"-EXIF:UserComment={A1111}",
        f"-XMP-iptcExt:DigitalSourceType={IPTC}trainedAlgorithmicMedia",
        "-XMP-xmp:CreatorTool=Midjourney",
        "-XMP-xmpMM:HistoryAction=created",
        "-XMP-xmpMM:HistorySoftwareAgent=Midjourney",
        "-IPTC:OriginatingProgram=Midjourney",
    )
    efface = ICI / "er001-effacees.jpg"
    shutil.copy(temoin, efface)
    exiftool(efface, "-all=")
    for nom, source_ in (
        ("retouche", "compositeWithTrainedAlgorithmicMedia"),
        ("montage", "compositeSynthetic"),
    ):
        declare = ICI / f"er001-{nom}-temoin.jpg"
        shutil.copy(base, declare)
        exiftool(declare, f"-XMP-iptcExt:DigitalSourceType={IPTC}{source_}")
        sans = ICI / f"er001-{nom}-effacee.jpg"
        shutil.copy(declare, sans)
        exiftool(sans, "-all=")

    graphies = ICI / "er002-graphies.jpg"
    shutil.copy(base, graphies)
    exiftool(
        graphies,
        f"-EXIF:Software={HOMOGLYPHE_M}idjourney",
        "-EXIF:UserComment=Steps : 30, Sampler : Euler a, CFG scale : 7, Seed : 1",
        "-XMP-iptcExt:DigitalSourceType=trained algorithmic media",
        f"-XMP-xmp:CreatorTool=Mid{SANS_CHASSE}journey",
        "-XMP-xmpMM:HistoryAction=created",
        "-XMP-xmpMM:HistorySoftwareAgent=FLUX.1 [dev]",
        "-IPTC:OriginatingProgram=Mid-journey",
    )

    jpeg = base.read_bytes()
    valeur = f"{IPTC}trainedAlgorithmicMedia"
    espace = f'xmlns:Iptc4xmpExt="{NS_IPTC}"'
    formes = {
        "attribut": app1_xmp("", f'{espace} Iptc4xmpExt:DigitalSourceType="{valeur}"'),
        "prefixe": app1_xmp(
            f"<iptc:DigitalSourceType>{valeur}</iptc:DigitalSourceType>", f'xmlns:iptc="{NS_IPTC}"'
        ),
        "ressource": app1_xmp(f'<Iptc4xmpExt:DigitalSourceType rdf:resource="{valeur}"/>', espace),
        "alternative": app1_xmp(
            "<Iptc4xmpExt:DigitalSourceType><rdf:Alt>"
            f'<rdf:li xml:lang="x-default">{valeur}</rdf:li>'
            "</rdf:Alt></Iptc4xmpExt:DigitalSourceType>",
            espace,
        ),
    }
    for nom, segment_ in formes.items():
        ecrire(f"er003-{nom}.jpg", apres_soi(jpeg, segment_))
    premier = app1_xmp("", 'xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmp:Rating="1"')
    ecrire("er003-second-paquet.jpg", apres_soi(jpeg, premier, formes["attribut"]))

    photo = ICI / "er007-temoin.jpg"
    shutil.copy(base, photo)
    exiftool(photo, "-EXIF:Make=Canon", "-EXIF:Model=Canon EOS 400D DIGITAL")
    accuse = ICI / "er007-accuse.jpg"
    shutil.copy(photo, accuse)
    exiftool(
        accuse,
        "-EXIF:Software=Midjourney",
        f"-XMP-iptcExt:DigitalSourceType={IPTC}trainedAlgorithmicMedia",
    )

    capture = ICI / "er008-temoin.jpg"
    shutil.copy(base, capture)
    exiftool(
        capture,
        "-EXIF:UserComment=Screenshot",
        "-XMP-exif:UserComment=Screenshot",
        "-IPTC:SpecialInstructions=FBMD01000a8a0300000a1e0000",
    )
    sans = ICI / "er008-effacees.jpg"
    shutil.copy(capture, sans)
    exiftool(sans, "-all=")


def textes_png(dossier: Path) -> None:
    """ER-004, ER-005, ER-008 : blocs texte d'un PNG."""
    petit = dossier / "petit.png"
    outil(
        "magick", "-seed", "102", "-size", "32x32", "plasma:fractal", "-strip",
        "-define", "png:exclude-chunks=date,time", f"png:{petit}",
    )  # fmt: skip
    source = petit.read_bytes()
    generation = [
        texte_png("parameters", f"un chat\n{A1111}"),
        texte_png("prompt", '{"3": {"class_type": "KSampler", "inputs": {}}}'),
        texte_png("invokeai_metadata", "{}"),
        texte_png("sd-metadata", "{}"),
        texte_png("Software", "Stable Diffusion"),
    ]
    ecrire("er004-temoin.png", png_avec(source, generation))
    ecrire("er004-apres-iend.png", png_avec(source, [], tuple(generation)))
    ecrire(
        "er005-mots-cles.png",
        png_avec(
            source,
            [
                texte_png("Parameters", f"un chat\n{A1111}"),
                texte_png("Prompt", '{"3": {"class_type": "KSampler", "inputs": {}}}'),
                texte_png("InvokeAI_metadata", "{}"),
                texte_png("SD-metadata", "{}"),
                texte_png("software", "Stable Diffusion"),
            ],
        ),
    )
    ecrire("er008-temoin.png", png_avec(source, [texte_png("Software", "gnome-screenshot")]))
    ecrire("er008-effacees.png", png_avec(source, []))


def generateurs() -> None:
    """ER-006 : générateur nommé par un document ou un média, puis écrit autrement."""
    chatgpt, chatgpt_ = "ChatGPT", f"{HOMOGLYPHE_C}hatGPT"
    suno, suno_ = "Suno", f"{HOMOGLYPHE_S}uno"
    comfy, comfy_ = "ComfyUI", f"{HOMOGLYPHE_C}omfyUI"

    def pdf_(nom: str) -> bytes:
        texte = nom.encode("utf-16-be")
        chaine = b"<FEFF" + texte.hex().upper().encode() + b">"
        return pdf_info(b"<</Creator" + chaine + b"/Producer" + chaine + b">>")

    def docx(nom: str) -> bytes:
        return docx_(app_=app(f"<Application>{nom}</Application>"))

    def odt(nom: str) -> bytes:
        return odt_(meta(f"<meta:generator>{nom}</meta:generator>"))

    def mp3_(nom: str) -> bytes:
        return mp3(id3v2(texte_id3(b"TSSE", nom)))

    def flac_(nom: str) -> bytes:
        champ = f"ENCODER={nom}".encode()
        return flac(bloc_flac(4, commentaires(b"reference libFLAC 1.4.3", champ)))

    def wav_(nom: str) -> bytes:
        return wav(liste_info((b"ISFT", nom.encode("utf-8"))))

    def webm_(nom: str) -> bytes:
        return webm(info(texte_ebml(0x5741, nom)), tags(tag(simple("ENCODER", nom))))

    def mp4(nom: str) -> bytes:
        ilst = meta_itunes(element_ilst(b"\xa9too", donnee(1, nom.encode("utf-8"))))
        return quicktime(boite(b"udta", ilst), majeure=b"isom")

    def mov(nom: str) -> bytes:
        return quicktime(boite(b"udta", texte_qt(b"\xa9swr", nom.encode("utf-8"))), majeure=b"qt  ")

    cas = {
        "pdf": (pdf_, chatgpt, chatgpt_, "pdf"),
        "docx": (docx, chatgpt, chatgpt_, "docx"),
        "odt": (odt, chatgpt, chatgpt_, "odt"),
        "mp3": (mp3_, suno, suno_, "mp3"),
        "flac": (flac_, suno, suno_, "flac"),
        "wav": (wav_, suno, suno_, "wav"),
        "webm": (webm_, comfy, comfy_, "webm"),
        "mp4": (mp4, comfy, comfy_, "mp4"),
        "mov": (mov, comfy, comfy_, "mov"),
    }
    for nom, (fabrique, vrai, deguise, extension) in cas.items():
        ecrire(f"er006-{nom}-temoin.{extension}", fabrique(vrai))
        ecrire(f"er006-{nom}.{extension}", fabrique(deguise))


def exif_minimal(fichier: Path) -> None:
    """Un bloc EXIF qui ne porte que l'orientation, comme en écrit une rotation sans perte."""
    exiftool(fichier, "-IFD0:Orientation#=1")


def profils(dossier: Path) -> None:
    """ER-009 : profil de messagerie ou d'encodeur masqué par un bloc EXIF minimal."""
    mozjpeg = [
        list(_table_ijg(_MOZJPEG_LUMINANCE[3], 75, False)),
        list(_table_ijg(_MOZJPEG_CHROMINANCE[3], 75, False)),
    ]
    cas = {
        "paysage": (degrade(dossier, 1600, 1200), ("-quality", "75")),
        "portrait": (degrade(dossier, 1200, 1600), ("-quality", "75")),
        "carre": (degrade(dossier, 1600, 1600), ("-quality", "75")),
        "deux-qualites": (plasma(dossier), ("-quality", "90,70")),
    }
    for nom, (source, options) in cas.items():
        ecrire(f"er009-{nom}-temoin.jpg", cjpeg(source, *options))
    source = plasma(dossier)
    ecrire("er009-mozjpeg-temoin.jpg", jpeg_aux_tables(source, dossier, "mozjpeg", mozjpeg))
    ffmpeg = dossier / "ffmpeg.jpg"
    outil(
        "ffmpeg", "-v", "error", "-y", "-i", source, "-q:v", "5", "-fflags", "+bitexact",
        "-flags", "+bitexact", ffmpeg,
    )  # fmt: skip
    ecrire("er009-ffmpeg-temoin.jpg", ffmpeg.read_bytes())
    for nom in (*cas, "mozjpeg", "ffmpeg"):
        cible = ICI / f"er009-{nom}.jpg"
        shutil.copy(ICI / f"er009-{nom}-temoin.jpg", cible)
        exif_minimal(cible)


def empreintes(identifiant: str) -> set[str]:
    """Empreintes de tables que nomme une règle du catalogue livré."""
    chemin = RACINE / "src" / "voight_kampff" / "donnees" / "catalogue" / "regles" / "image.toml"
    with chemin.open("rb") as flux:
        regle = next(r for r in tomllib.load(flux)["regle"] if r["identifiant"] == identifiant)
    return {v for c in regle["condition"] for v in c.get("parmi", ())}


def tables_de_la_regle(releve: list[dict[str, Any]], identifiant: str) -> list[list[int]]:
    """Tables du relevé de T40c, en trois composantes, que nomme cette règle."""
    nommees = empreintes(identifiant)
    entree = next(e for e in releve if e["empreinte"] in nommees and 3 in e["composantes"])
    return tables_de(entree)


PHOTOSHOP = {3: 8, 5: 9, 6: 10, 7: 11, 8: 12, 9: 13, 10: 14, 11: 15, 12: 16}
"""Niveau de Photoshop et numéro de la règle R-IMAGE qui le nomme."""
APPAREILS = {
    "apple": (17, "Apple", "iPhone"),
    "canon": (18, "Canon", "Canon PowerShot A560"),
    "kodak": (19, "EASTMAN KODAK COMPANY", "KODAK EASYSHARE C340 ZOOM DIGITAL CAMERA"),
    "olympus": (20, "OLYMPUS IMAGING CORP.", "FE20,X15,C25"),
    "panasonic": (21, "Panasonic", "DMC-FX35"),
    "sony": (22, "SONY", "DSC-W55"),
}
"""Marque, numéro de la règle R-IMAGE qui la nomme, fabricant et modèle écrits dans l'EXIF."""


def tables(dossier: Path) -> None:
    """ER-010 : tables de Photoshop ; ER-011 : tables d'appareils posées sur une image générée."""
    source = plasma(dossier, 64, 64)
    releve = releve_t40c()
    for niveau, numero in PHOTOSHOP.items():
        jeu = tables_de_la_regle(releve, f"R-IMAGE-{numero:03d}")
        ecrire(f"er010-photoshop-{niveau}.jpg", jpeg_aux_tables(source, dossier, "ps", jeu))
    reencode = ICI / "er010-reencode.jpg"
    reencode.write_bytes(cjpeg(source, "-quality", "90"))
    exif_minimal(reencode)

    # Image générée : l'échantillon SDXL de T32, filigrane retiré par un recadrage (ER-012).
    generee = dossier / "generee.ppm"
    outil(
        "magick", DONNEES / "dwtdct" / "sdxl.png", "-crop", "255x255+1+1", "+repage",
        f"ppm:{generee}",
    )  # fmt: skip
    temoin = ICI / "er011-temoin.jpg"
    temoin.write_bytes(cjpeg(generee, "-quality", "90"))
    exiftool(temoin, "-EXIF:Make=Canon", "-EXIF:Model=Canon PowerShot A560")
    for marque, (numero, fabricant, modele) in APPAREILS.items():
        jeu = tables_de_la_regle(releve, f"R-IMAGE-{numero:03d}")
        fichier = ICI / f"er011-{marque}.jpg"
        fichier.write_bytes(jpeg_aux_tables(generee, dossier, marque, jeu))
        exiftool(fichier, f"-EXIF:Make={fabricant}", f"-EXIF:Model={modele}")


def filigranes(dossier: Path) -> None:
    """ER-012, ER-013 : filigrane dwtDct effacé par un recadrage ou une recompression."""
    dwtdct = DONNEES / "dwtdct"
    for nom in ("sd1", "sdxl"):
        outil(
            "magick", dwtdct / f"{nom}.png", "-crop", "255x255+1+1", "+repage", "-strip",
            "-define", "png:exclude-chunks=date,time", ICI / f"er012-{nom}-recadre.png",
        )  # fmt: skip
    sdxl = dossier / "sdxl.ppm"
    outil("magick", dwtdct / "sdxl.png", f"ppm:{sdxl}")
    ecrire("er013-sdxl-q75.jpg", cjpeg(sdxl, "-quality", "75"))
    flux = dossier / "flux.ppm"
    flux.write_bytes(outil("djpeg", dwtdct / "flux.jpg"))
    ecrire("er013-flux-q90.jpg", cjpeg(flux, "-quality", "90"))


def double_compression(dossier: Path) -> None:
    """ER-015 : collage recompressé sans trace de double compression (méthode de
    ``tests/donnees/ela/generer.sh``, graine 42)."""
    source = dossier / "source.ppm"
    outil(
        "magick", "-seed", "42", "-size", "256x192", "plasma:fractal", "-attenuate", "0.4",
        "+noise", "Gaussian", f"ppm:{source}",
    )  # fmt: skip
    q60 = dossier / "q60.ppm"
    q60.write_bytes(outil("djpeg", entree=cjpeg(source, "-quality", "60")))
    collage = dossier / "collage.ppm"
    outil(
        "magick", q60, "(", source, "-crop", "64x64+96+64", ")", "-geometry", "+96+64",
        "-composite", f"ppm:{collage}",
    )  # fmt: skip
    ecrire("er015-temoin.jpg", cjpeg(collage, "-quality", "92"))
    ecrire("er015-meme-qualite.jpg", cjpeg(collage, "-quality", "60"))
    decale = dossier / "decale.ppm"
    outil("magick", collage, "-crop", "252x188+4+4", "+repage", f"ppm:{decale}")
    ecrire("er015-decale.jpg", cjpeg(decale, "-quality", "92"))


def ghostscript(source: Path, cible: Path, *options: str) -> None:
    outil("gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER", *options, f"-sOutputFile={cible}", source)


def pdf_reecrits() -> None:
    """ER-016 à ER-019 : PDF retouchés, aplatis en images ou réécrits."""
    pages, revisions = DONNEES / "pages", DONNEES / "revisions"
    ghostscript(pages / "cache.pdf", ICI / "er016-image.pdf", "-sDEVICE=pdfimage8", "-r72")
    ecrire_gs = {
        "er017-modifie-gs.pdf": revisions / "modifie.pdf",
        "er017-hors-plage-gs.pdf": pages / "hors_plage.pdf",
        "er017-signe-modifie-gs.pdf": revisions / "signe_modifie.pdf",
        "er019-cache-gs.pdf": pages / "cache.pdf",
        "er019-fusion-gs.pdf": pages / "fusion.pdf",
    }
    for nom, source in ecrire_gs.items():
        ghostscript(source, ICI / nom, "-sDEVICE=pdfwrite", "-dOmitInfoDate", "-dOmitID")
    outil("pdftocairo", "-pdf", pages / "cache.pdf", ICI / "er018-cache-cairo.pdf")


def pdf_accuse() -> None:
    """ER-020 : un PDF authentique, puis le même texte reposé sur un rectangle blanc, en une
    mise à jour incrémentale : le texte affiché ne change pas."""
    texte = b"BT /F1 12 Tf 72 700 Td (Montant : 1250,00) Tj ET"
    objets = {
        1: b"<</Type/Catalog/Pages 2 0 R>>",
        2: b"<</Type/Pages/Kids[3 0 R]/Count 1>>",
        3: b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 612 792]/Contents 4 0 R"
        b"/Resources<</Font<</F1 5 0 R>>>>>>",
        4: _flux(texte),
        5: b"<</Type/Font/Subtype/Type1/BaseFont/Helvetica/Encoding/WinAnsiEncoding>>",
    }
    authentique = pdf(objets)
    ecrire("er020-temoin.pdf", authentique)
    mise_a_jour = {
        3: b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 612 792]/Contents[4 0 R 6 0 R]"
        b"/Resources<</Font<</F1 5 0 R>>>>>>",
        6: _flux(b"1 1 1 rg 70 694 200 20 re f 0 0 0 rg " + texte),
    }
    ecrire("er020-accuse.pdf", pdf(mise_a_jour, base=authentique))


def _flux(donnees: bytes) -> bytes:
    return f"<</Length {len(donnees)}>>stream\n".encode() + donnees + b"\nendstream"


def polyglotte(dossier: Path) -> None:
    """ER-025 : un JPEG suivi d'un PDF retouché."""
    jpeg = cjpeg(plasma(dossier), "-quality", "92")
    ecrire("er025-jpeg-pdf.jpg", jpeg + (DONNEES / "pages" / "cache.pdf").read_bytes())


def main() -> None:
    for ancien in ICI.iterdir():
        if ancien.suffix not in (".py", ".toml"):
            ancien.unlink()
    with tempfile.TemporaryDirectory() as temporaire:
        dossier = Path(temporaire)
        declarations(dossier, plasma(dossier))
        textes_png(dossier)
        generateurs()
        profils(dossier)
        tables(dossier)
        filigranes(dossier)
        double_compression(dossier)
        pdf_reecrits()
        pdf_accuse()
        polyglotte(dossier)


if __name__ == "__main__":
    main()
