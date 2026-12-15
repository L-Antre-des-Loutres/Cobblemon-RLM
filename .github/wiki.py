"""Génère les pages du wiki, en français et en anglais, à partir des fichiers du mod.

Usage : python .github/wiki.py <dossier du wiki>
Les pages générées commencent par MARQUE et sont réécrites à chaque fois. Les autres pages
du wiki ne sont jamais modifiées.

Langues : les pages françaises gardent leur nom (« Méganium », « Talents »...). Les pages anglaises
prennent le nom anglais suivi de « (EN) » (« Meganium (EN) », « Abilities (EN) »), car un wiki
GitHub n'a qu'un espace de noms et les Fakemons s'appellent pareil dans les deux langues.
Chaque page renvoie vers sa traduction. Textes du jeu : fichiers fr_fr.json et en_us.json.

Images : media/wiki/pokemon/<id>.png, où <id> est l'entrée du Pokédex RLM sans « cobblemon: »
(meganium-rlm.png, mawile-poison.png, wamek.png...). Variantes : <id>_<variante>.png
(meganium-rlm_shiny.png...). <id>_mega.png est affichée dans la section Méga-Évolution.
"""
import json
import re
import shutil
import sys
import unicodedata
import tempfile
import urllib.request
import zipfile
from pathlib import Path

# Le jar de Cobblemon donne ses textes et ses espèces, dont les formes RLM reprennent les données.
# Sa version Modrinth est celle du mod, dans gradle.properties.
MODRINTH = "https://api.modrinth.com/v2/version/"
AGENT = {"User-Agent": "L-Antre-des-Loutres/Cobblemon-RLM (wiki)"}
# Adresse complète : sur la page d'accueil, un chemin relatif ne mène pas au dossier du wiki.
ADRESSE = "https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/wiki"
MARQUE = "<!-- Page générée automatiquement : les modifications faites ici seront perdues. -->\n\n"
PAGE_PAR_DEFAUT = "Welcome to the "

RACINE = Path(__file__).resolve().parent.parent
RESSOURCES = RACINE / "common/src/main/resources"
DATA = RESSOURCES / "data/cobblemon"
MEGAS = RESSOURCES / "data/rlm_megas/mega_showdown/mega"
IMAGES = RACINE / "media/wiki/pokemon"

# Ce qu'une forme reprend de son espèce quand elle ne le précise pas, comme dans le jeu.
HERITAGE = ["primaryType", "secondaryType", "baseStats", "abilities", "moves", "height", "weight", "evYield", "riding", "shoulderMountable"]

# Tous les textes propres au wiki, par langue. Les noms de Pokémon, types, talents, attaques et objets
# viennent des fichiers de langue du jeu.
LANGUES = {
    "fr": {
        "fichier": "fr_fr",
        "suffixe": "",
        "drapeau": "🇫🇷 Français",
        "virgule": ",",
        "stats": {
            "hp": "PV",
            "attack": "Attaque",
            "defence": "Défense",
            "special_attack": "Attaque Spéciale",
            "special_defence": "Défense Spéciale",
            "speed": "Vitesse",
        },
        "raretes": {"common": "Commun", "uncommon": "Peu commun", "rare": "Rare", "ultra-rare": "Ultra-rare", "boss": "Boss"},
        "methodes": {
            "grounded": "Sauvage, au sol",
            "submerged": "Sauvage, sous l'eau",
            "surface": "Sauvage, à la surface de l'eau",
            "seafloor": "Sauvage, au fond de l'eau",
            "lavafloor": "Sauvage, dans la lave",
            "fishing": "Pêche",
        },
        "biomes": {
            "#cobblemon:is_beach": "plages",
            "#cobblemon:is_deep_dark": "deep dark",
            "#cobblemon:is_desert": "déserts",
            "#cobblemon:is_end": "l'End",
            "#cobblemon:is_floral": "biomes fleuris",
            "#cobblemon:is_forest": "forêts",
            "#cobblemon:is_freezing": "biomes gelés",
            "#cobblemon:is_jungle": "jungles",
            "#cobblemon:is_magical": "biomes magiques",
            "#cobblemon:is_mountain": "montagnes",
            "#cobblemon:is_ocean": "océans",
            "#cobblemon:is_overworld": "tout l'Overworld",
            "#cobblemon:is_plains": "plaines",
            "#cobblemon:is_sky": "ciel",
            "#cobblemon:is_snowy_forest": "forêts enneigées",
            "#cobblemon:is_snowy_taiga": "taïgas enneigées",
            "#cobblemon:is_spooky": "biomes lugubres",
            "#cobblemon:is_swamp": "marais",
            "#cobblemon:nether/is_soul_sand": "vallées des âmes (Nether)",
            "#minecraft:is_nether": "le Nether",
            "minecraft:river": "rivières",
        },
        "blocs": {
            "minecraft:soul_sand": "sable des âmes",
            "minecraft:soul_soil": "terre des âmes",
            "minecraft:soul_fire": "feu des âmes",
            "minecraft:soul_campfire": "feu de camp des âmes",
            "minecraft:soul_torch": "torche des âmes",
            "minecraft:soul_wall_torch": None,  # même bloc que la torche, pour le lecteur
            "minecraft:soul_lantern": "lanterne des âmes",
        },
        "autres_attaques": {"egg": "Par reproduction", "tm": "Par CT", "tutor": "Par maître des capacités", "legacy": "Héritées"},
        # Formes dont le nom de page prend une précision : mawile-poison -> « Mysdibule (Poison) ».
        # Pas de « RLM » dans les noms : tout le wiki parle des formes RLM.
        "formes": {"ciel": "Ciel", "ocean": "Océan", "volcan": "Volcan", "poison": "Poison", "dragon": "Dragon"},
        "niveau": "au niveau {}",
        "en_tenant": "en tenant {}",
        "bonheur": "avec {} de bonheur",
        "avec": "avec {}",
        "particuliere": "condition particulière",
        "et": " et ",
        "type": "Type",
        "talent": "Talent",
        "talent_cache": "Talent caché",
        "pre_evolution": "Pré-évolution",
        "forme_normale": "{} (forme normale)",
        "evolution": "Évolution",
        "taille_poids": "Taille / Poids",
        "monture": "Monture",
        "epaule": "Sur l'épaule",
        "oui": "Oui",
        "stat": "Stat",
        "base": "Base",
        "ev": "EV donnés",
        "total": "Total",
        "apparitions": "Apparitions",
        "methode": "Méthode",
        "rarete": "Rareté",
        "niveaux": "Niveaux",
        "a": " à ",
        "poids": "Poids",
        "biomes_titre": "Biomes",
        "pres_de": "près de : ",
        "chef": "Chef de horde",
        "horde": "En horde",
        "attaques_titre": "Attaques",
        "colonne_niveau": "Niveau",
        "colonne_attaque": "Attaque",
        "mega_titre": "Méga-Évolution",
        "nom": "Nom",
        "gemme": "Méga-Gemme",
        "nom_mega": "Méga-{}",
        "effet": "Effet",
        "identifiant": "Identifiant",
        "pokemon": "Pokémon",
        "page_talents": "Talents",
        "page_attaques": "Attaques",
        "page_megas": "Méga-Évolutions",
        "page_accueil": "Home",
        "accueil": "Accueil",
        "intro_talents": "Les talents inédits de Cobblemon RLM.",
        "intro_attaques": "Les attaques inédites de Cobblemon RLM.",
        "intro_megas": (
            "Les Méga-Évolutions nécessitent [Cobblemon: Mega Showdown](https://modrinth.com/mod/cobblemon-mega-showdown). "
            "Les formes régionales et les Fakemons restent utilisables sans lui."
        ),
        "intro_accueil": (
            "Cobblemon RLM ajoute à Cobblemon les formes régionales, les Fakemons et les Méga-Évolutions "
            "du Royaume de Loutre Mer."
        ),
        "famille": "Famille {}",
        "nouveautes": "Nouveautés de combat",
        "regionales": "Formes régionales",
        "fakemons": "Fakemons",
        "combat": "Combat",
    },
    "en": {
        "fichier": "en_us",
        "suffixe": " (EN)",
        "drapeau": "🇬🇧 English",
        "virgule": ".",
        "stats": {
            "hp": "HP",
            "attack": "Attack",
            "defence": "Defense",
            "special_attack": "Special Attack",
            "special_defence": "Special Defense",
            "speed": "Speed",
        },
        "raretes": {"common": "Common", "uncommon": "Uncommon", "rare": "Rare", "ultra-rare": "Ultra-rare", "boss": "Boss"},
        "methodes": {
            "grounded": "Wild, on the ground",
            "submerged": "Wild, underwater",
            "surface": "Wild, on the water surface",
            "seafloor": "Wild, on the seafloor",
            "lavafloor": "Wild, in lava",
            "fishing": "Fishing",
        },
        "biomes": {
            "#cobblemon:is_beach": "beaches",
            "#cobblemon:is_deep_dark": "deep dark",
            "#cobblemon:is_desert": "deserts",
            "#cobblemon:is_end": "the End",
            "#cobblemon:is_floral": "floral biomes",
            "#cobblemon:is_forest": "forests",
            "#cobblemon:is_freezing": "freezing biomes",
            "#cobblemon:is_jungle": "jungles",
            "#cobblemon:is_magical": "magical biomes",
            "#cobblemon:is_mountain": "mountains",
            "#cobblemon:is_ocean": "oceans",
            "#cobblemon:is_overworld": "the whole Overworld",
            "#cobblemon:is_plains": "plains",
            "#cobblemon:is_sky": "sky",
            "#cobblemon:is_snowy_forest": "snowy forests",
            "#cobblemon:is_snowy_taiga": "snowy taigas",
            "#cobblemon:is_spooky": "spooky biomes",
            "#cobblemon:is_swamp": "swamps",
            "#cobblemon:nether/is_soul_sand": "soul sand valleys (Nether)",
            "#minecraft:is_nether": "the Nether",
            "minecraft:river": "rivers",
        },
        "blocs": {
            "minecraft:soul_sand": "soul sand",
            "minecraft:soul_soil": "soul soil",
            "minecraft:soul_fire": "soul fire",
            "minecraft:soul_campfire": "soul campfire",
            "minecraft:soul_torch": "soul torch",
            "minecraft:soul_wall_torch": None,
            "minecraft:soul_lantern": "soul lantern",
        },
        "autres_attaques": {"egg": "By breeding", "tm": "By TM", "tutor": "By move tutor", "legacy": "Legacy"},
        # Noms de forme du jeu en anglais (« Sunflora (Ciel) » y garde « Ciel »).
        "formes": {"ciel": "Ciel", "ocean": "Ocean", "volcan": "Volcan", "poison": "Poison", "dragon": "Dragon"},
        "niveau": "at level {}",
        "en_tenant": "holding {}",
        "bonheur": "with {} friendship",
        "avec": "using {}",
        "particuliere": "special condition",
        "et": " and ",
        "type": "Type",
        "talent": "Ability",
        "talent_cache": "Hidden Ability",
        "pre_evolution": "Pre-evolution",
        "forme_normale": "{} (regular form)",
        "evolution": "Evolution",
        "taille_poids": "Height / Weight",
        "monture": "Rideable",
        "epaule": "Shoulder mount",
        "oui": "Yes",
        "stat": "Stat",
        "base": "Base",
        "ev": "EV yield",
        "total": "Total",
        "apparitions": "Spawns",
        "methode": "Method",
        "rarete": "Rarity",
        "niveaux": "Levels",
        "a": " to ",
        "poids": "Weight",
        "biomes_titre": "Biomes",
        "pres_de": "near: ",
        "chef": "Herd leader",
        "horde": "In a herd",
        "attaques_titre": "Moves",
        "colonne_niveau": "Level",
        "colonne_attaque": "Move",
        "mega_titre": "Mega Evolution",
        "nom": "Name",
        "gemme": "Mega Stone",
        "nom_mega": "Mega {}",
        "effet": "Effect",
        "identifiant": "ID",
        "pokemon": "Pokémon",
        "page_talents": "Abilities",
        "page_attaques": "Moves",
        "page_megas": "Mega Evolutions",
        "page_accueil": "Home",
        "accueil": "Home",
        "intro_talents": "The new abilities of Cobblemon RLM.",
        "intro_attaques": "The new moves of Cobblemon RLM.",
        "intro_megas": (
            "Mega Evolutions require [Cobblemon: Mega Showdown](https://modrinth.com/mod/cobblemon-mega-showdown). "
            "The regional forms and the Fakemon work without it."
        ),
        "intro_accueil": (
            "Cobblemon RLM adds the regional forms, Fakemon and Mega Evolutions "
            "of the Otter-Sea Kingdom (Royaume de Loutre Mer) to Cobblemon."
        ),
        "famille": "{} family",
        "nouveautes": "Battle additions",
        "regionales": "Regional forms",
        "fakemons": "Fakemon",
        "combat": "Battle",
    },
}
# Langue des pages en cours de génération (voir generer).
L = LANGUES["fr"]


def lire(chemin):
    return json.loads(chemin.read_text(encoding="utf-8"))


def telecharger(adresse):
    with urllib.request.urlopen(urllib.request.Request(adresse, headers=AGENT), timeout=300) as reponse:
        return reponse.read()


def jar_cobblemon():
    """Le jar de Cobblemon, gardé dans le dossier temporaire entre deux lancements."""
    proprietes = (RACINE / "gradle.properties").read_text(encoding="utf-8")
    version = re.search(r"^cobblemon_fabric_version_id=(\S+)", proprietes, re.M)[1]
    cache = Path(tempfile.gettempdir()) / f"cobblemon-{version}.jar"
    if not cache.exists():
        fichier = next(f for f in json.loads(telecharger(MODRINTH + version))["files"] if f["primary"])
        cache.write_bytes(telecharger(fichier["url"]))
    return zipfile.ZipFile(cache)


COBBLEMON = None


def cobblemon():
    """(textes du jar par fichier de langue, espèces du jar)."""
    global COBBLEMON
    if COBBLEMON is None:
        jar = jar_cobblemon()
        especes = {}
        for nom in jar.namelist():
            if re.fullmatch(r"data/cobblemon/species/[^/]+/[^/]+\.json", nom):
                especes[Path(nom).stem] = json.loads(jar.read(nom))
        langues = {l["fichier"]: json.loads(jar.read(f"assets/cobblemon/lang/{l['fichier']}.json")) for l in LANGUES.values()}
        COBBLEMON = langues, especes
    return COBBLEMON


def textes(langue):
    fichier = LANGUES[langue]["fichier"]
    tous = dict(cobblemon()[0][fichier])
    for espace in ("cobblemon", "cobblemonrlm", "rlm_megas"):
        tous |= lire(RESSOURCES / f"assets/{espace}/lang/{fichier}.json")
    return tous


def heritage(espece, forme):
    manquants = [cle for cle in HERITAGE if cle not in forme]
    if not manquants:
        return forme
    base = cobblemon()[1].get(espece, {})
    return {cle: base[cle] for cle in manquants if cle in base} | forme


def sans_accent(texte):
    return unicodedata.normalize("NFD", texte).encode("ascii", "ignore").lower()


def nombre(valeur):
    return f"{valeur:g}".replace(".", L["virgule"])


def page(nom):
    """Nom de la page d'un titre dans la langue en cours : « Abilities » -> « Abilities (EN) »."""
    return nom + L["suffixe"]


def lien(nom, texte=None):
    """Lien vers une page, affiché sans la marque de langue.

    Les pages marquées ont un lien Markdown : la barre de [[texte|page]] couperait les tableaux.
    """
    if not L["suffixe"]:
        return f"[[{texte}|{nom}]]" if texte else f"[[{nom}]]"
    return f"[{texte or nom}]({adresse(page(nom))})"


def aspects_de(texte):
    """« haxorus rlm=true poison=true » -> ("haxorus", {"rlm", "poison"})."""
    mots = texte.split()
    return mots[0].split(":")[-1], {m.removesuffix("=true") for m in mots[1:] if not m.endswith("=false")}


class Pokemon:
    def __init__(self, ident, espece, forme, txt, fakemon):
        self.ident, self.espece, self.forme, self.fakemon = ident, espece, forme, fakemon
        self.aspects = set(forme.get("aspects", []))
        self.nom_espece = txt.get(f"cobblemon.species.{espece}.name", espece.capitalize())
        if fakemon:
            self.nom = self.nom_espece
        else:
            # D'après l'entrée du Pokédex : haxorus-rlm a l'aspect poison mais reste « Tranchodon ».
            forme = ident.partition("-")[2]
            self.nom = self.nom_espece + (f" ({L['formes'].get(forme, forme.capitalize())})" if forme != "rlm" else "")
        self.page = page(self.nom)
        self.lien = lien(self.nom)
        self.avant = None  # Pokemon de la pré-évolution, ou nom affichable si elle n'est pas dans le mod
        self.megas = []


def fakemons():
    especes = {}
    for fichier in sorted((DATA / "species/custom").glob("*.json")):
        espece = lire(fichier)
        # Les évolutions vers une forme RLM sont parfois déclarées dans la forme « normal » (Minibule).
        for forme in espece.get("forms", []):
            espece["evolutions"] = espece.get("evolutions", []) + forme.get("evolutions", [])
        especes[espece["name"]] = espece
    return especes


def ajouts():
    """Toutes les formes de species_additions, par espèce."""
    formes = {}
    for fichier in sorted((DATA / "species_additions").glob("*.json")):
        ajout = lire(fichier)
        espece = ajout["target"].split(":")[-1]
        formes.setdefault(espece, []).extend(ajout.get("forms", []))
    return formes


def trouver(tous, espece, aspects):
    """Le Pokémon du mod qui correspond le mieux à une espèce et à des aspects."""
    candidats = [p for p in tous.values() if p.espece == espece and p.aspects <= aspects | {"rlm"}]
    candidats.sort(key=lambda p: len(p.aspects & aspects), reverse=True)
    return candidats[0] if candidats else None


def pokemons(txt):
    customs, formes = fakemons(), ajouts()
    ordre = [e.split(":")[-1] for e in lire(DATA / "dexes/cobblemonrlm.json")["entries"]]
    ordre += [e for e in customs if e not in ordre]  # Fakemons hors Pokédex (Kotora...)
    tous = {}
    for ident in ordre:
        espece, _, suffixe = ident.partition("-")
        if espece in customs:
            tous[ident] = Pokemon(ident, espece, customs[espece], txt, True)
            continue
        for forme in formes.get(espece, []):
            if suffixe and suffixe in forme.get("aspects", []) and "mega" not in forme.get("aspects", []):
                tous[ident] = Pokemon(ident, espece, heritage(espece, forme), txt, False)
                break
        # Sans forme RLM (Tournegrin...), l'entrée n'a pas de page.

    for p in tous.values():
        avant = p.forme.get("preEvolution")
        if avant:
            espece, aspects = aspects_de(avant)
            if espece != p.espece:
                p.avant = trouver(tous, espece, aspects | p.aspects) or txt.get(
                    f"cobblemon.species.{espece}.name", espece.capitalize()
                )
    # Pré-évolutions déclarées seulement dans les évolutions (Minibule -> Mysdibule (Poison)...).
    for p in tous.values():
        for evo in p.forme.get("evolutions", []):
            suivant = trouver(tous, *aspects_de(evo["result"]))
            if suivant and suivant is not p and not isinstance(suivant.avant, Pokemon):
                suivant.avant = p

    # Méga-Évolutions : formes « mega », rattachées à la forme dont elles reprennent les aspects.
    for espece, liste in formes.items():
        vues = set()
        for forme in liste:
            aspects = set(forme.get("aspects", []))
            if "mega" not in aspects or forme["name"] in vues:
                continue
            vues.add(forme["name"])
            base = trouver(tous, espece, aspects - {"mega"})
            if base:
                base.megas.append(forme)
    return tous


def types(forme, txt):
    ids = [forme.get("primaryType"), forme.get("secondaryType")]
    return " / ".join(txt.get(f"cobblemon.type.{t}", t) for t in ids if t)


def talent(identifiant, txt):
    nom = txt.get(f"cobblemon.ability.{identifiant}", identifiant)
    if (DATA / f"abilities/{identifiant}.js").exists():
        nom = f"**{nom}** ({lien(L['page_talents'])})"
    return nom


def attaque(identifiant, txt):
    identifiant = identifiant.strip()
    nom = txt.get(f"cobblemon.move.{identifiant}", identifiant)
    if (DATA / f"moves/{identifiant}.js").exists():
        nom = f"**{nom}** ({lien(L['page_attaques'])})"
    return nom


def objet(identifiant, txt):
    espace, _, nom = identifiant.partition(":")
    return txt.get(f"item.{espace}.{nom}", txt.get(f"block.{espace}.{nom}", nom.replace("_", " ")))


def balise(p, fichier, largeur):
    return f'<img src="{ADRESSE}/images/{fichier}" alt="{p.nom}" width="{largeur}">'


def images(p):
    """<id>.png en premier, puis <id>_<variante>.png (shiny...), sans la Méga-Évolution."""
    trouvees = [
        f for f in IMAGES.glob("*.png")
        if (f.stem == p.ident or f.stem.startswith(p.ident + "_")) and f.stem != f"{p.ident}_mega"
    ]
    trouvees.sort(key=lambda f: (f.stem != p.ident, f.stem))
    if not trouvees:
        return ""
    titres = [f.stem[len(p.ident) + 1:].replace("_", " ").capitalize() or "Normal" for f in trouvees]
    balises = [balise(p, f.name, 300) for f in trouvees]
    return tableau(titres, [balises]) if len(balises) > 1 else balises[0] + "\n"


def tableau(entetes, lignes, centre=False):
    rangees = [entetes, [":---:" if centre else "---"] * len(entetes), *lignes]
    return "\n".join("| " + " | ".join(str(c) for c in r) + " |" for r in rangees) + "\n"


def evolution(evo, txt):
    conditions = []
    for c in evo.get("requirements") or []:
        variante = c.get("variant")
        if variante == "level":
            conditions.append(L["niveau"].format(c["minLevel"]))
        elif variante == "held_item":
            conditions.append(L["en_tenant"].format(objet(c["itemCondition"], txt)))
        elif variante == "friendship":
            conditions.append(L["bonheur"].format(c["minFriendship"]))
        else:
            conditions.append(L["particuliere"])
    if evo.get("variant") == "item_interact" and evo.get("requiredContext"):
        conditions.insert(0, L["avec"].format(objet(evo["requiredContext"], txt)))
    return L["et"].join(conditions) or L["particuliere"]


def talents(forme, txt):
    lignes = []
    normaux = list(dict.fromkeys(a for a in forme.get("abilities", []) if not a.startswith("h:")))
    caches = [a[2:] for a in forme.get("abilities", []) if a.startswith("h:") and a[2:] not in normaux]
    if normaux:
        lignes.append([f"**{L['talent']}**", ", ".join(talent(a, txt) for a in normaux)])
    if caches:
        lignes.append([f"**{L['talent_cache']}**", ", ".join(talent(a, txt) for a in caches)])
    return lignes


def fiche(p, tous, txt):
    f = p.forme
    lignes = [[f"**{L['type']}**", types(f, txt)], *talents(f, txt)]
    if isinstance(p.avant, Pokemon):
        lignes.append([f"**{L['pre_evolution']}**", p.avant.lien])
    elif p.avant:
        lignes.append([f"**{L['pre_evolution']}**", L["forme_normale"].format(p.avant)])
    for evo in f.get("evolutions", []):
        suivant = trouver(tous, *aspects_de(evo["result"]))
        espece = aspects_de(evo["result"])[0]
        nom = suivant.lien if suivant else L["forme_normale"].format(txt.get(f"cobblemon.species.{espece}.name", espece.capitalize()))
        lignes.append([f"**{L['evolution']}**", f"{nom} {evolution(evo, txt)}"])
    if "height" in f and "weight" in f:
        lignes.append([f"**{L['taille_poids']}**", f"{nombre(f['height'] / 10)} m / {nombre(f['weight'] / 10)} kg"])
    if f.get("riding"):
        lignes.append([f"**{L['monture']}**", L["oui"]])
    if f.get("shoulderMountable"):
        lignes.append([f"**{L['epaule']}**", L["oui"]])
    return tableau(["", ""], lignes)


def table_stats(forme):
    base = forme.get("baseStats")
    ev = forme.get("evYield", {})
    lignes = [[nom, base[cle], f"+{ev[cle]}" if ev.get(cle) else "-"] for cle, nom in L["stats"].items()]
    lignes.append([f"**{L['total']}**", f"**{sum(base.values())}**", ""])
    return tableau([L["stat"], L["base"], L["ev"]], lignes)


def stats(p):
    return "## Stats\n\n" + table_stats(p.forme) if p.forme.get("baseStats") else ""


def biomes(condition):
    noms = [L["biomes"].get(b, f"`{b}`") for b in condition.get("biomes", [])]
    blocs = [L["blocs"].get(b, f"`{b}`") for b in condition.get("neededNearbyBlocks", [])]
    if blocs := [b for b in blocs if b]:
        noms.append(L["pres_de"] + ", ".join(blocs))
    return ", ".join(noms)


def apparitions(p):
    lignes = []
    for fichier in sorted((DATA / "spawn_pool_world").rglob("*.json")):
        contenu = lire(fichier)
        for s in contenu["spawns"] if contenu.get("enabled", True) else []:
            # Une horde n'a pas de « pokemon » : ses membres sont dans « herdablePokemon ».
            membres = s.get("herdablePokemon", [s])
            for m in membres:
                if "pokemon" not in m:
                    continue
                espece, aspects = aspects_de(m["pokemon"])
                if espece != p.espece or not p.aspects <= aspects or (not p.fakemon and not aspects):
                    continue
                methode = L["methodes"].get(s.get("spawnablePositionType", "grounded"), s.get("spawnablePositionType"))
                niveau_groupe = s.get("level", s.get("levelRange"))
                niveaux = niveau_groupe if m is s or m.get("isLeader") else m.get("levelRange", niveau_groupe)
                if m is not s:
                    role = L["chef"] if m.get("isLeader") else L["horde"]
                    methode = f"{role} ({methode[0].lower()}{methode[1:]})"
                rarete = L["raretes"].get(s["bucket"], s["bucket"])
                lignes.append([methode, rarete, str(niveaux).replace("-", L["a"]), nombre(s["weight"]), biomes(s.get("condition", {}))])
    if not lignes:
        return ""
    return f"## {L['apparitions']}\n\n" + tableau([L["methode"], L["rarete"], L["niveaux"], L["poids"], L["biomes_titre"]], lignes)


def attaques(p, txt):
    niveaux, autres = [], {cle: [] for cle in L["autres_attaques"]}
    if isinstance(p.avant, Pokemon):
        for evo in p.avant.forme.get("evolutions", []):
            espece, aspects = aspects_de(evo["result"])
            if espece == p.espece and p.aspects <= aspects | {"rlm"}:
                niveaux += [[L["evolution"], attaque(m, txt)] for m in evo.get("learnableMoves") or []]
    par_niveau = []
    for entree in p.forme.get("moves", []):
        source, identifiant = entree.split(":")
        if source.isdigit():
            par_niveau.append((int(source), attaque(identifiant, txt)))
        elif source in autres:
            autres[source].append(attaque(identifiant, txt))
    niveaux += [[n, nom] for n, nom in sorted(par_niveau, key=lambda a: a[0])]
    if not niveaux and not any(autres.values()):
        return ""
    contenu = f"## {L['attaques_titre']}\n\n" + tableau([L["colonne_niveau"], L["colonne_attaque"]], niveaux)
    for source, noms in autres.items():
        if noms:
            noms = sorted(set(noms), key=sans_accent)
            contenu += f"\n<details>\n<summary>{L['autres_attaques'][source]} ({len(noms)})</summary>\n\n{', '.join(noms)}\n\n</details>\n"
    return contenu


def gemmes(txt):
    """[(espèce, aspects requis, nom de la gemme)] d'après les fichiers de Mega Showdown."""
    liste = []
    for fichier in sorted(MEGAS.glob("*.json")):
        mega = lire(fichier)
        requis = {a for groupe in mega.get("aspect_conditions", {}).get("apply", {}).get("aspect", {}).get("required_aspects", []) for a in groupe}
        nom = txt.get(f"item.rlm_megas.{mega['showdown_id']}", mega["showdown_id"])
        for espece in mega.get("pokemons", []):
            liste.append((espece.lower(), requis, nom))
    return liste


def gemme(p, forme, txt):
    aspects = set(forme.get("aspects", [])) - {"mega"}
    trouvees = [(len(r), nom) for e, r, nom in gemmes(txt) if e == p.espece and r <= aspects]
    return max(trouvees)[1] if trouvees else "?"


def nom_mega(p):
    return L["nom_mega"].format(p.nom)


def megas(p, txt):
    contenu = ""
    for forme in p.megas:
        contenu += f"\n## {L['mega_titre']}\n\n"
        description = txt.get((forme.get("pokedex") or [""])[0], "")
        if description:
            contenu += f"> {description}\n\n"
        if (IMAGES / f"{p.ident}_mega.png").exists():
            contenu += balise(p, f"{p.ident}_mega.png", 300) + "\n\n"
        lignes = [[f"**{L['nom']}**", nom_mega(p)], [f"**{L['type']}**", types(forme, txt)], *talents(forme, txt)]
        lignes.append([f"**{L['gemme']}**", gemme(p, forme, txt)])
        contenu += tableau(["", ""], lignes)
        if forme.get("baseStats"):
            contenu += "\n" + table_stats(forme)
    return contenu


def description(p, txt):
    cle = (p.forme.get("pokedex") or [f"cobblemon.species.{p.ident}.desc"])[0]
    texte = txt.get(cle, "")
    return f"> {texte}\n" if texte and not texte.startswith("TODO") else ""


def page_pokemon(p, tous, txt):
    blocs = [description(p, txt), images(p), fiche(p, tous, txt), stats(p), apparitions(p), megas(p, txt), attaques(p, txt)]
    return "\n".join(b for b in blocs if b)


def familles(tous):
    groupes = {}
    for p in tous.values():
        premier = p
        while isinstance(premier.avant, Pokemon) and premier.avant is not p:
            premier = premier.avant
        groupes.setdefault(premier.nom_espece, []).append(p)
    return groupes


def adresse(nom_page):
    return f"{ADRESSE}/{nom_page.replace(' ', '-')}"


def vignette(p):
    """Le modèle du Pokémon, cliquable vers sa page."""
    if not (IMAGES / f"{p.ident}.png").exists():
        return ""
    return f'<a href="{adresse(p.page)}">{balise(p, f"{p.ident}.png", 200)}</a>'


def utilisateurs(tous, cle, identifiant):
    """Les Pokémon (et Méga-Évolutions) qui ont ce talent ou cette attaque."""
    noms = []
    for p in tous.values():
        for forme, nom in [(p.forme, p.lien), *[(m, f"{nom_mega(p)} ({p.lien})") for m in p.megas]]:
            valeurs = [v.split(":")[-1].strip() for v in forme.get(cle, [])]
            if identifiant in valeurs and nom not in noms:
                noms.append(nom)
    return noms


def page_nouveautes(tous, txt, dossier, cle, prefixe):
    lignes = []
    for script in sorted((DATA / dossier).glob("*.js"), key=lambda f: sans_accent(txt.get(f"cobblemon.{prefixe}.{f.stem}", f.stem))):
        ident = script.stem
        noms = utilisateurs(tous, cle, ident)
        if cle == "moves":  # attaques ajoutées à une espèce sans forme RLM (Grolem...)
            for fichier in sorted((DATA / "species_additions").glob("*.json")):
                ajout = lire(fichier)
                if any(m.split(":")[-1] == ident for m in ajout.get("moves", [])):
                    espece = ajout["target"].split(":")[-1]
                    noms.append(txt.get(f"cobblemon.species.{espece}.name", espece.capitalize()))
        lignes.append([
            f"**{txt.get(f'cobblemon.{prefixe}.{ident}', ident)}**",
            txt.get(f"cobblemon.{prefixe}.{ident}.desc", ""),
            f"`{ident}`",
            ", ".join(noms) or "-",
        ])
    return tableau([L["nom"], L["effet"], L["identifiant"], L["pokemon"]], lignes)


def page_megas(tous, txt):
    lignes = []
    for p in tous.values():
        for forme in p.megas:
            talents_mega = ", ".join(dict.fromkeys(txt.get(f"cobblemon.ability.{a.removeprefix('h:')}", a) for a in forme.get("abilities", [])))
            lignes.append([f"{nom_mega(p)} ({p.lien})", types(forme, txt), talents_mega, gemme(p, forme, txt)])
    return L["intro_megas"] + "\n\n" + tableau([L["pokemon"], L["type"], L["talent"], L["gemme"]], lignes)


def menu_combat():
    return "".join(f"- {lien(L[cle])}\n" for cle in ("page_talents", "page_attaques", "page_megas"))


def menu(tous):
    """Le menu d'une langue, pour la barre latérale."""
    # « tous » suit l'ordre du Pokédex RLM.
    regionales = "".join(f"- {p.lien}\n" for p in tous.values() if not p.fakemon)
    inedits = "".join(f"- {p.lien}\n" for p in tous.values() if p.fakemon)
    return (
        f"{lien(L['page_accueil'], L['accueil'])}\n\n**{L['regionales']}**\n\n{regionales}\n"
        f"**{L['fakemons']}**\n\n{inedits}\n**{L['combat']}**\n\n{menu_combat()}"
    )


def generer(langue):
    """{clé commune aux langues: (nom de page, contenu)} et le menu de la langue."""
    global L
    L = LANGUES[langue]
    txt = textes(langue)
    tous = pokemons(txt)

    pages = {p.ident: (p.page, page_pokemon(p, tous, txt)) for p in tous.values()}
    pages["talents"] = (page(L["page_talents"]), L["intro_talents"] + "\n\n" + page_nouveautes(tous, txt, "abilities", "abilities", "ability"))
    pages["attaques"] = (page(L["page_attaques"]), L["intro_attaques"] + "\n\n" + page_nouveautes(tous, txt, "moves", "moves", "move"))
    pages["megas"] = (page(L["page_megas"]), page_megas(tous, txt))

    accueil = L["intro_accueil"] + "\n"
    for nom, membres in familles(tous).items():
        accueil += f"\n## {L['famille'].format(nom)}\n\n" + tableau(
            [p.lien for p in membres], [[vignette(p) for p in membres], [types(p.forme, txt) for p in membres]], centre=True
        )
    accueil += f"\n## {L['nouveautes']}\n\n" + menu_combat()
    pages["accueil"] = (page(L["page_accueil"]), accueil)
    return pages, menu(tous)


def main(wiki):
    langues = {langue: generer(langue) for langue in LANGUES}

    pages = {}
    for langue, (contenus, _) in langues.items():
        for cle, (nom, contenu) in contenus.items():
            # Lien vers la même page dans les autres langues, en tête de page.
            traductions = [
                f"[{LANGUES[autre]['drapeau']}]({adresse(langues[autre][0][cle][0])})"
                for autre in LANGUES if autre != langue and cle in langues[autre][0]
            ]
            pages[nom] = (" · ".join(traductions) + "\n\n" if traductions else "") + contenu

    # Une seule barre latérale pour tout le wiki : le menu français, puis le menu anglais replié.
    francais, anglais = langues["fr"][1], langues["en"][1]
    pages["_Sidebar"] = f"{francais}\n<details>\n<summary>{LANGUES['en']['drapeau']}</summary>\n\n{anglais}\n</details>\n"
    # Pied de page commun à tous les wikis de L'Antre des Loutres.
    pages["_Footer"] = (RACINE / "docs/footer.md").read_text(encoding="utf-8")

    fichiers = {nom.replace(" ", "-") + ".md": contenu for nom, contenu in pages.items()}
    for ancien in wiki.glob("*.md"):
        if ancien.name not in fichiers and ancien.read_text(encoding="utf-8").startswith(MARQUE.strip()):
            ancien.unlink()
    for nom, contenu in fichiers.items():
        cible = wiki / nom
        actuel = cible.read_text(encoding="utf-8") if cible.exists() else ""
        if actuel and not actuel.startswith((MARQUE.strip(), PAGE_PAR_DEFAUT)):
            print(f"{nom} : écrite à la main, laissée telle quelle")
            continue
        cible.write_text(MARQUE + contenu, encoding="utf-8", newline="\n")
        print(f"{nom} : générée")

    dossier = wiki / "images"
    shutil.rmtree(dossier, ignore_errors=True)
    if captures := sorted(IMAGES.glob("*.png")):
        dossier.mkdir()
        for image in captures:
            shutil.copy(image, dossier)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
