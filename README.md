<a id="readme-top"></a>

<br/>
<div align="center">
  <a href="https://github.com/L-Antre-des-Loutres/Cobblemon-RLM">
    <img src="common/src/main/resources/assets/logos/CobblemonRLM-big.png" alt="Logo Cobblemon RLM" width="600">
  </a>

  <h3>Cobblemon RLM</h3>

  <p>
    Des formes régionales, des Fakemons et des Méga-Évolutions du Royaume de Loutre Mer pour Cobblemon.
    <br/>
    <a href="https://antredesloutres.fr/pokemon/wiki/pokedex/"><strong>Explorer le Pokédex »</strong></a>
    <br/><br/>
    <a href="https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/wiki">Wiki</a> |
    <a href="https://modrinth.com/project/cobblemon-rlm">Télécharger</a> |
    <a href="https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/issues/new">Signaler un bug</a> |
    <a href="https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/issues">Proposer une idée</a>
  </p>

  <a href="https://modrinth.com/project/cobblemon-rlm"><img src="https://img.shields.io/modrinth/dt/GC58bFHM?style=for-the-badge&amp;logo=modrinth&amp;label=T%C3%A9l%C3%A9chargements&amp;color=00AF5C" alt="Téléchargements Modrinth"></a>
  <img src="https://img.shields.io/badge/Minecraft-1.21.1-62B47A?style=for-the-badge" alt="Minecraft 1.21.1">
  <img src="https://img.shields.io/badge/Chargeurs-Fabric%20%2F%20NeoForge-3B82F6?style=for-the-badge" alt="Fabric et NeoForge">
  <img src="https://img.shields.io/badge/Licence-All%20Rights%20Reserved-EF4444?style=for-the-badge" alt="Licence : tous droits réservés">

  <p><a href="README_en.md">English version</a></p>
</div>
<br/>

Créé par l'**Antre des Loutres**, **Cobblemon RLM** enrichit [Cobblemon](https://cobblemon.com) avec les Pokémon de notre univers, leurs talents et leurs capacités exclusives.

> Depuis la version **1.7.0**, le datapack et ses ressources sont intégrés à un **mod**. Il s'installe avec un fichier `.jar` pour Fabric ou NeoForge et comprend les objets de méga-gemmes.

## Sommaire

- [Le wiki](#wiki)
- [Installation](#installation)
- [Objets, recettes et commandes](#usage)
- [Développement](#development)
- [Contact](#contact)
- [Contributeurs et crédits](#contributors)

<a id="wiki"></a>

## Le wiki

Les formes régionales RLM, les Fakemons, leurs talents, leurs capacités exclusives et les Méga-Évolutions sont décrits sur le [**wiki**](https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/wiki) : types, statistiques, évolutions, apparitions et attaques de chaque Pokémon.

Le pack comprend aussi des entrées de Pokédex pour ses Pokémon et une progression de succès consacrée aux captures.

<p align="right"><a href="#readme-top">Retour en haut</a></p>

<a id="installation"></a>

## Installation

La version actuelle du projet cible **Minecraft 1.21.1**, **Java 21** et **Cobblemon 1.8.2**.

| Dépendance | Nécessaire ? |
|------------|--------------|
| [Cobblemon](https://modrinth.com/mod/cobblemon) et ses dépendances | Oui |
| Fabric ou NeoForge | Oui, selon le fichier RLM choisi |
| [Fabric API](https://modrinth.com/mod/fabric-api) | Oui sur Fabric |
| [Cobblemon: Mega Showdown](https://modrinth.com/mod/cobblemon-mega-showdown) et ses dépendances | Pour les Méga-Évolutions et les recettes de méga-gemmes |

La compatibilité de développement utilise Fabric Loader **0.19.5**, NeoForge **21.1.251** et Mega Showdown **1.3.0+1.8.2+1.21.1-hotfix**.

<details>
  <summary>Installer avec Modrinth App</summary>

1. Créez ou ouvrez une instance **Minecraft 1.21.1** avec **Fabric** ou **NeoForge**.
2. Ajoutez **Cobblemon 1.8.2** et ses dépendances, ainsi que **Fabric API** si vous utilisez Fabric.
3. Depuis la [page de Cobblemon RLM](https://modrinth.com/project/cobblemon-rlm), choisissez le fichier correspondant à votre chargeur et ajoutez-le à cette instance.
4. Ajoutez **Mega Showdown** et ses dépendances si vous souhaitez utiliser les Méga-Évolutions.
5. Lancez le jeu et ouvrez votre monde.

</details>

<details>
  <summary>Installer manuellement, en solo ou sur un serveur</summary>

1. Installez **Fabric** ou **NeoForge** pour Minecraft **1.21.1**, puis **Cobblemon 1.8.2** et ses dépendances.
2. Téléchargez le `.jar` de **Cobblemon RLM** pour votre chargeur depuis [Modrinth](https://modrinth.com/project/cobblemon-rlm).
3. Placez ce fichier dans le dossier **`mods/`** de votre instance Minecraft.
4. Pour jouer sur un serveur, installez également le mod et ses dépendances dans le dossier **`mods/`** du serveur. Le client et le serveur doivent utiliser des versions compatibles.
5. Installez **Mega Showdown** si vous souhaitez utiliser les Méga-Évolutions et fabriquer les méga-gemmes.
6. Redémarrez le jeu ou le serveur.

Les données, modèles et textures sont inclus dans le mod : aucun pack de ressources supplémentaire n'est nécessaire.

</details>

<details>
  <summary>Mettre à jour depuis l'ancien datapack</summary>

Retirez l'ancien ZIP RLM du dossier **`datapacks/`** du monde, son éventuel pack de ressources séparé et l'ancien JAR RLM du dossier **`mods/`**, puis installez le nouveau mod.

Les nouveaux objets de méga-gemmes nécessitent le mod : placer son fichier dans `datapacks/` ou `resourcepacks/` ne remplace pas son installation dans `mods/`.

Les anciennes gemmes basées sur des teintures conservent leurs modèles et leurs données. Les nouveaux crafts produisent les vrais objets RLM ; les anciens inventaires ne sont pas convertis automatiquement.

</details>

<p align="right"><a href="#readme-top">Retour en haut</a></p>

<a id="usage"></a>

## Objets, recettes et commandes

<details>
  <summary>Fabriquer les méga-gemmes</summary>

Les cinq gemmes sont disponibles dans l'onglet créatif **Cobblemon RLM**. Avec Mega Showdown installé, elles peuvent aussi être fabriquées dans une **table de forge**.

Placez une **Méga-Pierre** (`mega_showdown:mega_stone`) dans l'emplacement de base, puis les gemmes Cobblemon indiquées ci-dessous dans les premier et troisième emplacements.

| Résultat | Premier emplacement | Base | Ajout |
|----------|---------------------|------|-------|
| **Pharampite RLM** | Gemme Électrik | Méga-Pierre | Gemme Spectre |
| **Flammikite** | Gemme Feu | Méga-Pierre | Gemme Électrik |
| **Mysdibulite RLM (Dragon)** | Gemme Dragon | Méga-Pierre | Gemme Fée |
| **Mysdibulite RLM (Poison)** | Gemme Poison | Méga-Pierre | Gemme Fée |
| **Guerriekite** | Gemme Insecte | Méga-Pierre | Gemme Dragon |

Sans Mega Showdown, les objets restent présents dans l'onglet créatif, mais leurs recettes et leurs effets de Méga-Évolution sont désactivés.

</details>

<details>
  <summary>Obtenir des Pokémon et des gemmes par commande</summary>

Ces commandes nécessitent les commandes activées en solo ou les permissions appropriées sur le serveur. Les noms d'espèces et les aspects utilisent leurs identifiants, même lorsque le jeu est en français.

```mcfunction
/pokegive @s flammiko
/pokegive @s rineshell
/pokegive @s tinywone
/pokegive @s wamek
/pokegive @s smowile
/pokegive @s kotora
/pokegive @s delphox rlm
/pokegive @s mawile rlm dragon
/pokegive @s mawile rlm poison
/pokegive @s sunflora rlm ciel
/pokegive @s sunflora rlm ocean
/pokegive @s sunflora rlm volcan
```

Pour Goupelin RLM, l'aspect `rlm=true` fonctionne également. Sans cet aspect, `/pokegive @s delphox` donne la forme normale, y compris lorsque Mega Showdown est installé.

```mcfunction
/give @s rlm_megas:ampharositerlm
/give @s rlm_megas:flammikite
/give @s rlm_megas:mawiliterlmdragon
/give @s rlm_megas:mawiliterlmpoison
/give @s rlm_megas:wamekite
```

Avec Mega Showdown installé, les gemmes obtenues par commande ou depuis l'onglet créatif reçoivent automatiquement les composants nécessaires à la Méga-Évolution.

</details>

<p align="right"><a href="#readme-top">Retour en haut</a></p>

<a id="development"></a>

## Développement

<details>
  <summary>Compiler le mod et lancer un environnement de développement</summary>

Utilisez un **JDK 21** et configurez `JAVA_HOME` vers ce JDK. Le wrapper Gradle est fourni dans le dépôt.

```sh
# Linux / macOS
./gradlew build
```

```powershell
# Windows
.\gradlew.bat build
```

Les deux mods installables sont regroupés dans **`build/libs/`** :

- `cobblemon-rlm-fabric-1.7.0.jar`
- `cobblemon-rlm-neoforge-1.7.0.jar`

Les versions sont centralisées dans [`gradle.properties`](gradle.properties). L'option `-Prelease_version=1.7.1` permet de remplacer la version lors d'une compilation pour publication.

| Module | Rôle |
|--------|------|
| [`common`](common) | Code partagé, objets, compatibilité Mega Showdown et ressources `assets/` et `data/` |
| [`fabric`](fabric) | Enregistrement Fabric, onglet créatif et métadonnées |
| [`neoforge`](neoforge) | Enregistrement NeoForge, onglet créatif et métadonnées |

Les sources communes sont compilées dans chaque mod. RLM n'ajoute pas de dépendance Architectury ; le JAR du module `common` ne doit pas être installé.

Pour lancer un client de développement :

```sh
./gradlew :fabric:runClient
./gradlew :neoforge:runClient
```

Sur Windows, remplacez `./gradlew` par `.\gradlew.bat`. Les tâches `:fabric:runServer` et `:neoforge:runServer` sont également disponibles.

Ces environnements chargent **Cobblemon**, **Mega Showdown**, **Cobblemon Trainers 1.1.0** et **JEI 19.27.0.340** par défaut. Utilisez `-PwithCobblemonTrainers=false` pour tester sans les dresseurs. Kotlin for Forge 5.12.0 est utilisé sur NeoForge. Utilisez `-PwithMegaShowdown=false` pour tester sans Mega Showdown. Ces dépendances de développement ne sont pas incluses dans les JAR distribués. La version de JEI est définie par `jei_version` ; redémarrez le jeu après sa modification.

Les clients utilisent jusqu'à **4 Go de mémoire** et ouvrent automatiquement la sauvegarde **`RLM-Test`** si elle existe dans le dossier `runs/client/saves/` du module. L'option `-PquickPlayWorld=` permet de revenir au menu principal.

Lorsqu'il a été généré localement, le fichier `build/client-test/Cobblemon-RLM-Test-1.7.0.mrpack` peut être importé dans Modrinth App. Il contient le mod Fabric, ses dépendances, JEI et le monde créatif **« RLM 1.7.0 - Test creatif »**, avec les cinq méga-gemmes et un Méga-Bracelet dans la barre rapide.

</details>

<details>
  <summary>Lancer les clients depuis IntelliJ IDEA</summary>

1. Ouvrez la racine du dépôt et importez le projet **Gradle**.
2. Dans **Settings → Build, Execution, Deployment → Build Tools → Gradle**, sélectionnez le **wrapper Gradle** et un **JDK 21** comme Gradle JVM.
3. Rechargez le projet Gradle, puis choisissez **RLM - Client Fabric** ou **RLM - Client NeoForge**.
4. Cliquez sur **Run ▶** pour lancer le client et consulter les journaux dans la fenêtre **Run**.

Les configurations sont partagées dans [`.run/`](.run). Les tâches `runClient` peuvent aussi être lancées depuis la fenêtre Gradle.

</details>

<details>
  <summary>Ajouter une gemme et suivre les versions</summary>

Pour ajouter une gemme, complétez l'énumération [`MegaGem`](common/src/main/java/fr/antredesloutres/cobblemonrlm/item/MegaGem.java), ses modèles, textures et traductions, sa recette dans [`data/rlm_megas/recipe/`](common/src/main/resources/data/rlm_megas/recipe) et le tag [`rlm_megas:mega_gems`](common/src/main/resources/data/rlm_megas/tags/item/mega_gems.json).

Les conditions de présence de Mega Showdown sont ajoutées aux recettes lors de la construction des mods Fabric et NeoForge.

Consultez le [changelog](CHANGELOG.md) pour les changements de version et le [guide de publication](.github/RELEASE.md) pour les releases.

</details>

<p align="right"><a href="#readme-top">Retour en haut</a></p>

<a id="contact"></a>

## Contact

Pour poser une question, signaler un bug ou proposer une idée, [ouvrez une issue sur GitHub](https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/issues).

Pour un bug, indiquez les versions de Minecraft, de Cobblemon et de RLM, votre chargeur (**Fabric** ou **NeoForge**), la présence éventuelle de Mega Showdown, les étapes pour reproduire le problème et les journaux utiles.

Retrouvez également le projet et son univers sur le [site de l'Antre des Loutres](https://antredesloutres.fr).

<p align="right"><a href="#readme-top">Retour en haut</a></p>

<a id="contributors"></a>

## Contributeurs et crédits

| Contribution | Crédit |
|--------------|--------|
| **Projet et univers RLM** | [Antre des Loutres](https://antredesloutres.fr) |
| **Design et développement** | [TheAzertor](https://github.com/Corentin-cott) · [RereBleue](https://github.com/matheo-1712) |
| **Modèles et textures de base** | [Cobblemon](https://cobblemon.com) |

<a href="https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=L-Antre-des-Loutres/Cobblemon-RLM" alt="Contributeurs de Cobblemon RLM">
</a>

<p align="right"><a href="#readme-top">Retour en haut</a></p>

## Dresseurs et Méga-Gemmes

[Cobblemon Trainers](https://modrinth.com/mod/cobblemon-trainers-rerebleue) est une dépendance optionnelle. Avec ce mod installé, cinq dresseurs apparaissent dans la catégorie « Maîtres des Méga-Gemmes RLM » du Battle Phone. Ils peuvent être appelés dans les plaines ; chacun possède un Pokémon niveau 50 tenant sa gemme RLM : Pharamp RLM, Flammiko, Mysdibule RLM Dragon, Mysdibule RLM Poison ou Guerriek.

Mega Showdown est également nécessaire pour leur Méga-Évolution. Les équipes utilisent les identifiants complets des objets (`@ rlm_megas:flammikite`, par exemple) et `battle.gimmicks: ["mega"]`. Les gemmes RLM existent aussi sans Mega Showdown : elles restent alors tenues, mais aucune Méga-Évolution ne se déclenche.

Pour un test administrateur : `/cobblemontrainers spawn cobblemonrlm:mega_trainers/flammiko`, puis `/cobblemontrainers debugai`. Vérifier en combat la transformation au premier tour. Le support des objets externes est confirmé dans le [parseur de Cobblemon Trainers](https://github.com/matheo-1712/cobblemon-trainers/blob/master/common/src/main/kotlin/matheo1712/cobbletrainers/parser/ShowdownTeamParser.kt) et les conditions sont décrites dans son [guide des gimmicks](https://github.com/matheo-1712/cobblemon-trainers/blob/master/docs/GIMMICKS.md).
