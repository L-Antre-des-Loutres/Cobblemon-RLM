"""Génère les pages du wiki à partir des fichiers du mod.

Usage : python .github/wiki.py <dossier du wiki>
Les pages générées commencent par MARQUE et sont réécrites à chaque fois. Les autres pages
du wiki ne sont jamais modifiées.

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

STATS = {
    "hp": "PV",
    "attack": "Attaque",
    "defence": "Défense",
    "special_attack": "Attaque Spéciale",
    "special_defence": "Défense Spéciale",
    "speed": "Vitesse",
}
RARETES = {"common": "Commun", "uncommon": "Peu commun", "rare": "Rare", "ultra-rare": "Ultra-rare", "boss": "Boss"}
METHODES = {
    "grounded": "Sauvage, au sol",
    "submerged": "Sauvage, sous l'eau",
    "surface": "Sauvage, à la surface de l'eau",
    "seafloor": "Sauvage, au fond de l'eau",
    "lavafloor": "Sauvage, dans la lave",
    "fishing": "Pêche",
}
BIOMES = {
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
}
BLOCS = {
    "minecraft:soul_sand": "sable des âmes",
    "minecraft:soul_soil": "terre des âmes",
    "minecraft:soul_fire": "feu des âmes",
    "minecraft:soul_campfire": "feu de camp des âmes",
    "minecraft:soul_torch": "torche des âmes",
    "minecraft:soul_wall_torch": None,  # même bloc que la torche, pour le lecteur
    "minecraft:soul_lantern": "lanterne des âmes",
}
AUTRES_ATTAQUES = {"egg": "Par reproduction", "tm": "Par CT", "tutor": "Par maître des capacités", "legacy": "Héritées"}
# Ce qu'une forme reprend de son espèce quand elle ne le précise pas, comme dans le jeu.
HERITAGE = ["primaryType", "secondaryType", "baseStats", "abilities", "moves", "height", "weight", "evYield", "riding", "shoulderMountable"]
# Formes dont le nom de page prend une précision : mawile-poison -> « Mysdibule (Poison) ».
# Pas de « RLM » dans les noms : tout le wiki parle des formes RLM.
FORMES = {"ciel": "Ciel", "ocean": "Océan", "volcan": "Volcan", "poison": "Poison", "dragon": "Dragon"}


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
    global COBBLEMON
    if COBBLEMON is None:
        jar = jar_cobblemon()
        especes = {}
        for nom in jar.namelist():
            if re.fullmatch(r"data/cobblemon/species/[^/]+/[^/]+\.json", nom):
                especes[Path(nom).stem] = json.loads(jar.read(nom))
        COBBLEMON = json.loads(jar.read("assets/cobblemon/lang/fr_fr.json")), especes
    return COBBLEMON


def textes():
    tous = dict(cobblemon()[0])
    for espace in ("cobblemon", "cobblemonrlm", "rlm_megas"):
        tous |= lire(RESSOURCES / f"assets/{espace}/lang/fr_fr.json")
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
    return f"{valeur:g}".replace(".", ",")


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
            self.nom = self.nom_espece + (f" ({FORMES.get(forme, forme.capitalize())})" if forme != "rlm" else "")
        self.lien = f"[[{self.nom}]]"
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
        nom = f"**{nom}** ([[Talents]])"
    return nom


def attaque(identifiant, txt):
    identifiant = identifiant.strip()
    nom = txt.get(f"cobblemon.move.{identifiant}", identifiant)
    if (DATA / f"moves/{identifiant}.js").exists():
        nom = f"**{nom}** ([[Attaques]])"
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
            conditions.append(f"au niveau {c['minLevel']}")
        elif variante == "held_item":
            conditions.append(f"en tenant {objet(c['itemCondition'], txt)}")
        elif variante == "friendship":
            conditions.append(f"avec {c['minFriendship']} de bonheur")
        else:
            conditions.append("condition particulière")
    if evo.get("variant") == "item_interact" and evo.get("requiredContext"):
        conditions.insert(0, f"avec {objet(evo['requiredContext'], txt)}")
    return " et ".join(conditions) or "condition particulière"


def talents(forme, txt):
    lignes = []
    normaux = list(dict.fromkeys(a for a in forme.get("abilities", []) if not a.startswith("h:")))
    caches = [a[2:] for a in forme.get("abilities", []) if a.startswith("h:") and a[2:] not in normaux]
    if normaux:
        lignes.append(["**Talent**", ", ".join(talent(a, txt) for a in normaux)])
    if caches:
        lignes.append(["**Talent caché**", ", ".join(talent(a, txt) for a in caches)])
    return lignes


def fiche(p, tous, txt):
    f = p.forme
    lignes = [["**Type**", types(f, txt)], *talents(f, txt)]
    if isinstance(p.avant, Pokemon):
        lignes.append(["**Pré-évolution**", p.avant.lien])
    elif p.avant:
        lignes.append(["**Pré-évolution**", f"{p.avant} (forme normale)"])
    for evo in f.get("evolutions", []):
        suivant = trouver(tous, *aspects_de(evo["result"]))
        espece = aspects_de(evo["result"])[0]
        nom = suivant.lien if suivant else txt.get(f"cobblemon.species.{espece}.name", espece.capitalize()) + " (forme normale)"
        lignes.append(["**Évolution**", f"{nom} {evolution(evo, txt)}"])
    if "height" in f and "weight" in f:
        lignes.append(["**Taille / Poids**", f"{nombre(f['height'] / 10)} m / {nombre(f['weight'] / 10)} kg"])
    if f.get("riding"):
        lignes.append(["**Monture**", "Oui"])
    if f.get("shoulderMountable"):
        lignes.append(["**Sur l'épaule**", "Oui"])
    return tableau(["", ""], lignes)


def table_stats(forme):
    base = forme.get("baseStats")
    ev = forme.get("evYield", {})
    lignes = [[nom, base[cle], f"+{ev[cle]}" if ev.get(cle) else "-"] for cle, nom in STATS.items()]
    lignes.append(["**Total**", f"**{sum(base.values())}**", ""])
    return tableau(["Stat", "Base", "EV donnés"], lignes)


def stats(p):
    return "## Stats\n\n" + table_stats(p.forme) if p.forme.get("baseStats") else ""


def biomes(condition):
    noms = [BIOMES.get(b, f"`{b}`") for b in condition.get("biomes", [])]
    blocs = [BLOCS.get(b, f"`{b}`") for b in condition.get("neededNearbyBlocks", [])]
    if blocs := [b for b in blocs if b]:
        noms.append("près de : " + ", ".join(blocs))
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
                methode = METHODES.get(s.get("spawnablePositionType", "grounded"), s.get("spawnablePositionType"))
                niveau_groupe = s.get("level", s.get("levelRange"))
                niveaux = niveau_groupe if m is s or m.get("isLeader") else m.get("levelRange", niveau_groupe)
                if m is not s:
                    role = "Chef de horde" if m.get("isLeader") else "En horde"
                    methode = f"{role} ({methode[0].lower()}{methode[1:]})"
                rarete = RARETES.get(s["bucket"], s["bucket"])
                lignes.append([methode, rarete, str(niveaux).replace("-", " à "), nombre(s["weight"]), biomes(s.get("condition", {}))])
    if not lignes:
        return ""
    return "## Apparitions\n\n" + tableau(["Méthode", "Rareté", "Niveaux", "Poids", "Biomes"], lignes)


def attaques(p, txt):
    niveaux, autres = [], {cle: [] for cle in AUTRES_ATTAQUES}
    if isinstance(p.avant, Pokemon):
        for evo in p.avant.forme.get("evolutions", []):
            espece, aspects = aspects_de(evo["result"])
            if espece == p.espece and p.aspects <= aspects | {"rlm"}:
                niveaux += [["Évolution", attaque(m, txt)] for m in evo.get("learnableMoves") or []]
    par_niveau = []
    for entree in p.forme.get("moves", []):
        source, identifiant = entree.split(":")
        if source.isdigit():
            par_niveau.append((int(source), attaque(identifiant, txt)))
        elif source in AUTRES_ATTAQUES:
            autres[source].append(attaque(identifiant, txt))
    niveaux += [[n, nom] for n, nom in sorted(par_niveau, key=lambda a: a[0])]
    if not niveaux and not any(autres.values()):
        return ""
    page = "## Attaques\n\n" + tableau(["Niveau", "Attaque"], niveaux)
    for source, noms in autres.items():
        if noms:
            noms = sorted(set(noms), key=sans_accent)
            page += f"\n<details>\n<summary>{AUTRES_ATTAQUES[source]} ({len(noms)})</summary>\n\n{', '.join(noms)}\n\n</details>\n"
    return page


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
    return f"Méga-{p.nom}"


def megas(p, txt):
    page = ""
    for forme in p.megas:
        page += f"\n## Méga-Évolution\n\n"
        description = txt.get((forme.get("pokedex") or [""])[0], "")
        if description:
            page += f"> {description}\n\n"
        if (IMAGES / f"{p.ident}_mega.png").exists():
            page += balise(p, f"{p.ident}_mega.png", 300) + "\n\n"
        lignes = [["**Nom**", nom_mega(p)], ["**Type**", types(forme, txt)], *talents(forme, txt)]
        lignes.append(["**Méga-Gemme**", gemme(p, forme, txt)])
        page += tableau(["", ""], lignes)
        if forme.get("baseStats"):
            page += "\n" + table_stats(forme)
    return page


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


def vignette(p):
    """Le modèle du Pokémon, cliquable vers sa page."""
    if not (IMAGES / f"{p.ident}.png").exists():
        return ""
    return f'<a href="{ADRESSE}/{p.nom.replace(" ", "-")}">{balise(p, f"{p.ident}.png", 200)}</a>'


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
    return tableau(["Nom", "Effet", "Identifiant", "Pokémon"], lignes)


def page_megas(tous, txt):
    lignes = []
    for p in tous.values():
        for forme in p.megas:
            talents_mega = ", ".join(dict.fromkeys(txt.get(f"cobblemon.ability.{a.removeprefix('h:')}", a) for a in forme.get("abilities", [])))
            lignes.append([f"{nom_mega(p)} ({p.lien})", types(forme, txt), talents_mega, gemme(p, forme, txt)])
    return (
        "Les Méga-Évolutions nécessitent [Cobblemon: Mega Showdown](https://modrinth.com/mod/cobblemon-mega-showdown). "
        "Les formes régionales et les Fakemons restent utilisables sans lui.\n\n"
        + tableau(["Pokémon", "Type", "Talent", "Méga-Gemme"], lignes)
    )


def main(wiki):
    txt = textes()
    tous = pokemons(txt)
    groupes = familles(tous)

    pages = {p.nom: page_pokemon(p, tous, txt) for p in tous.values()}
    pages["Talents"] = "Les talents inédits de Cobblemon RLM.\n\n" + page_nouveautes(tous, txt, "abilities", "abilities", "ability")
    pages["Attaques"] = "Les attaques inédites de Cobblemon RLM.\n\n" + page_nouveautes(tous, txt, "moves", "moves", "move")
    pages["Méga-Évolutions"] = page_megas(tous, txt)

    accueil = (
        "Cobblemon RLM ajoute à Cobblemon les formes régionales, les Fakemons et les Méga-Évolutions "
        "du Royaume de Loutre Mer.\n"
    )
    for nom, membres in groupes.items():
        accueil += f"\n## Famille {nom}\n\n" + tableau(
            [p.lien for p in membres], [[vignette(p) for p in membres], [types(p.forme, txt) for p in membres]], centre=True
        )
    combat = "- [[Talents]]\n- [[Attaques]]\n- [[Méga-Évolutions]]\n"
    accueil += "\n## Nouveautés de combat\n\n" + combat
    # « tous » suit l'ordre du Pokédex RLM.
    regionales = "".join(f"- {p.lien}\n" for p in tous.values() if not p.fakemon)
    inedits = "".join(f"- {p.lien}\n" for p in tous.values() if p.fakemon)
    menu = f"[[Accueil|Home]]\n\n**Formes régionales**\n\n{regionales}\n**Fakemons**\n\n{inedits}\n**Combat**\n\n{combat}"
    pages["Home"], pages["_Sidebar"] = accueil, menu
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
