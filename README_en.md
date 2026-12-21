<a id="readme-top"></a>

<br/>
<div align="center">
  <a href="https://github.com/L-Antre-des-Loutres/Cobblemon-RLM">
    <img src="common/src/main/resources/assets/logos/CobblemonRLM-big.png" alt="Cobblemon RLM logo" width="600">
  </a>

  <h3>Cobblemon RLM</h3>

  <p>
    Regional forms, Fakemon and Mega Evolutions from the Royaume de Loutre Mer for Cobblemon.
    <br/>
    <a href="https://antredesloutres.fr/pokemon/wiki/pokedex/"><strong>Explore the Pokédex »</strong></a>
    <br/><br/>
    <a href="https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/wiki/Home-(EN)">Wiki</a> |
    <a href="https://modrinth.com/project/cobblemon-rlm">Download</a> |
    <a href="https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/issues/new">Report a bug</a> |
    <a href="https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/issues">Request a feature</a>
  </p>

  <a href="https://modrinth.com/project/cobblemon-rlm"><img src="https://img.shields.io/modrinth/dt/GC58bFHM?style=for-the-badge&amp;logo=modrinth&amp;label=Downloads&amp;color=00AF5C" alt="Modrinth downloads"></a>
  <img src="https://img.shields.io/badge/Minecraft-1.21.1-62B47A?style=for-the-badge" alt="Minecraft 1.21.1">
  <img src="https://img.shields.io/badge/Loaders-Fabric%20%2F%20NeoForge-3B82F6?style=for-the-badge" alt="Fabric and NeoForge">
  <img src="https://img.shields.io/badge/License-All%20Rights%20Reserved-EF4444?style=for-the-badge" alt="License: all rights reserved">

  <p><a href="README.md">Version française</a></p>
</div>
<br/>

Created by **Antre des Loutres**, **Cobblemon RLM** expands [Cobblemon](https://cobblemon.com) with Pokémon from our universe, along with exclusive abilities and moves.

> Since version **1.7.0**, the datapack and its resources are bundled in a **mod**. Install the Fabric or NeoForge `.jar` to use its content and registered Mega Gem items.

## Table of Contents

- [The wiki](#wiki)
- [Installation](#installation)
- [Items, recipes and commands](#usage)
- [Development](#development)
- [Contact](#contact)
- [Contributors and credits](#contributors)

<a id="wiki"></a>

## The wiki

The RLM regional forms, the Fakemon, their abilities, their exclusive moves and the Mega Evolutions are described on the [**wiki**](https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/wiki/Home-(EN)) (available in English and French): types, stats, evolutions, spawns and moves of every Pokémon.

The pack also includes Pokédex entries for its Pokémon and a set of advancements dedicated to catching them.

<p align="right"><a href="#readme-top">Back to top</a></p>

<a id="installation"></a>

## Installation

The current project version targets **Minecraft 1.21.1**, **Java 21** and **Cobblemon 1.8.2**.

| Dependency | Required? |
|------------|-----------|
| [Cobblemon](https://modrinth.com/mod/cobblemon) and its dependencies | Yes |
| Fabric or NeoForge | Yes, matching your RLM file |
| [Fabric API](https://modrinth.com/mod/fabric-api) | Yes on Fabric |
| [Cobblemon: Mega Showdown](https://modrinth.com/mod/cobblemon-mega-showdown) and its dependencies | For Mega Evolutions and Mega Gem recipes |

Development uses Fabric Loader **0.19.5**, NeoForge **21.1.251** and Mega Showdown **1.3.0+1.8.2+1.21.1-hotfix**.

<details>
  <summary>Install with Modrinth App</summary>

1. Create or open a **Minecraft 1.21.1** instance with **Fabric** or **NeoForge**.
2. Add **Cobblemon 1.8.2** and its dependencies, plus **Fabric API** if you use Fabric.
3. From the [Cobblemon RLM page](https://modrinth.com/project/cobblemon-rlm), select the file for your loader and add it to that instance.
4. Add **Mega Showdown** and its dependencies if you want to use Mega Evolutions.
5. Launch the game and open your world.

</details>

<details>
  <summary>Install manually in singleplayer or on a server</summary>

1. Install **Fabric** or **NeoForge** for Minecraft **1.21.1**, then **Cobblemon 1.8.2** and its dependencies.
2. Download the **Cobblemon RLM** `.jar` for your loader from [Modrinth](https://modrinth.com/project/cobblemon-rlm).
3. Put the file in your Minecraft instance's **`mods/`** folder.
4. For multiplayer, also install the mod and its dependencies in the server's **`mods/`** folder. Client and server versions must be compatible.
5. Install **Mega Showdown** to use Mega Evolutions and craft Mega Gems.
6. Restart the game or server.

The mod includes its data, models and textures. No additional resource pack is needed.

</details>

<details>
  <summary>Update from the old datapack</summary>

Remove the old RLM ZIP from the world's **`datapacks/`** folder, any separate RLM resource pack and the old RLM JAR from **`mods/`**, then install the new mod.

The new Mega Gem items require the mod. Putting its file in `datapacks/` or `resourcepacks/` does not replace installing it in `mods/`.

Legacy dye-based gems retain their models and data. New recipes produce the registered RLM items; existing inventories are not converted automatically.

</details>

<p align="right"><a href="#readme-top">Back to top</a></p>

<a id="usage"></a>

## Items, recipes and commands

<details>
  <summary>Craft the Mega Gems</summary>

All five gems are available in the **Cobblemon RLM** creative tab. With Mega Showdown installed, they can also be crafted at a **smithing table**.

Place a **Mega Stone** (`mega_showdown:mega_stone`) in the base slot, then add the Cobblemon gems listed below in the first and third slots.

| Result | First slot | Base | Addition |
|--------|------------|------|----------|
| **Ampharosite RLM** | Electric Gem | Mega Stone | Ghost Gem |
| **Flammikite** | Fire Gem | Mega Stone | Electric Gem |
| **Mawilite RLM (Dragon)** | Dragon Gem | Mega Stone | Fairy Gem |
| **Mawilite RLM (Poison)** | Poison Gem | Mega Stone | Fairy Gem |
| **Wamekite** | Bug Gem | Mega Stone | Dragon Gem |

Without Mega Showdown, the items remain in the creative tab, but their recipes and Mega Evolution effects are disabled.

</details>

<details>
  <summary>Get Pokémon and gems through commands</summary>

These commands require cheats in singleplayer or the appropriate server permissions. Species names and aspects use their identifiers regardless of your game's language.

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

For RLM Delphox, `rlm=true` also works. Without this aspect, `/pokegive @s delphox` gives the normal form, including when Mega Showdown is installed.

```mcfunction
/give @s rlm_megas:ampharositerlm
/give @s rlm_megas:flammikite
/give @s rlm_megas:mawiliterlmdragon
/give @s rlm_megas:mawiliterlmpoison
/give @s rlm_megas:wamekite
```

With Mega Showdown installed, gems obtained through commands or the creative tab automatically receive its required Mega Evolution components.

</details>

<p align="right"><a href="#readme-top">Back to top</a></p>

<a id="development"></a>

## Development

<details>
  <summary>Build the mod and launch a development environment</summary>

Use a **JDK 21** and point `JAVA_HOME` to it. The repository includes the Gradle wrapper.

```sh
# Linux / macOS
./gradlew build
```

```powershell
# Windows
.\gradlew.bat build
```

Both installable mods are collected in **`build/libs/`**:

- `cobblemon-rlm-fabric-1.7.0.jar`
- `cobblemon-rlm-neoforge-1.7.0.jar`

Versions are defined in [`gradle.properties`](gradle.properties). Use `-Prelease_version=1.7.1` to override the version for a release build.

| Module | Role |
|--------|------|
| [`common`](common) | Shared code, items, Mega Showdown compatibility and `assets/` and `data/` resources |
| [`fabric`](fabric) | Fabric registration, creative tab and metadata |
| [`neoforge`](neoforge) | NeoForge registration, creative tab and metadata |

Common sources are compiled into each mod. RLM adds no Architectury dependency; do not install the `common` module JAR.

To launch a development client:

```sh
./gradlew :fabric:runClient
./gradlew :neoforge:runClient
```

On Windows, replace `./gradlew` with `.\gradlew.bat`. The `:fabric:runServer` and `:neoforge:runServer` tasks are also available.

These environments load **Cobblemon**, **Mega Showdown**, **Cobblemon Trainers 1.1.0** and **JEI 19.27.0.340** by default. Use `-PwithCobblemonTrainers=false` to test without trainers. NeoForge uses Kotlin for Forge 5.12.0. Use `-PwithMegaShowdown=false` to test without Mega Showdown. Development dependencies are not embedded in the distributed JARs. JEI's version is set by `jei_version`; restart the game after changing it.

Clients use up to **4 GB of memory** and automatically open **`RLM-Test`** when that save exists in the module's `runs/client/saves/` folder. Use `-PquickPlayWorld=` to open the main menu instead.

When generated locally, `build/client-test/Cobblemon-RLM-Test-1.7.0.mrpack` can be imported into Modrinth App. It includes the Fabric mod, its dependencies, JEI and the creative test world **“RLM 1.7.0 - Test creatif”**, with all five Mega Gems and a Mega Bracelet in the hotbar.

</details>

<details>
  <summary>Launch clients from IntelliJ IDEA</summary>

1. Open the repository root and import the **Gradle** project.
2. In **Settings → Build, Execution, Deployment → Build Tools → Gradle**, select the **Gradle wrapper** and a **JDK 21** as the Gradle JVM.
3. Reload the Gradle project, then select **RLM - Client Fabric** or **RLM - Client NeoForge**.
4. Click **Run ▶** to launch the client and view logs in the **Run** window.

Shared configurations live in [`.run/`](.run). You can also launch `runClient` tasks from the Gradle tool window.

</details>

<details>
  <summary>Add a gem and follow releases</summary>

To add a gem, update the [`MegaGem` enum](common/src/main/java/fr/antredesloutres/cobblemonrlm/item/MegaGem.java), its models, textures and translations, its recipe in [`data/rlm_megas/recipe/`](common/src/main/resources/data/rlm_megas/recipe) and the [`rlm_megas:mega_gems` tag](common/src/main/resources/data/rlm_megas/tags/item/mega_gems.json).

Mega Showdown presence conditions are added to recipes when building the Fabric and NeoForge mods.

See the [changelog](CHANGELOG.md) for version changes and the [publication guide](.github/RELEASE.md) for releases.

</details>

<p align="right"><a href="#readme-top">Back to top</a></p>

<a id="contact"></a>

## Contact

To ask a question, report a bug or suggest a feature, [open a GitHub issue](https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/issues).

For bugs, include your Minecraft, Cobblemon and RLM versions, your loader (**Fabric** or **NeoForge**), whether Mega Showdown is installed, reproduction steps and relevant logs.

You can also explore the project and its universe on the [Antre des Loutres website](https://antredesloutres.fr).

<p align="right"><a href="#readme-top">Back to top</a></p>

<a id="contributors"></a>

## Contributors and credits

| Contribution | Credit |
|--------------|--------|
| **Project and RLM universe** | [Antre des Loutres](https://antredesloutres.fr) |
| **Design and development** | [TheAzertor](https://github.com/Corentin-cott) · [RereBleue](https://github.com/matheo-1712) |
| **Base models and textures** | [Cobblemon](https://cobblemon.com) |

<a href="https://github.com/L-Antre-des-Loutres/Cobblemon-RLM/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=L-Antre-des-Loutres/Cobblemon-RLM" alt="Cobblemon RLM contributors">
</a>

<p align="right"><a href="#readme-top">Back to top</a></p>

## Trainers and Mega Stones

[Cobblemon Trainers](https://modrinth.com/mod/cobblemon-trainers-rerebleue) is an optional dependency. It adds five trainers to the Battle Phone under RLM Mega Stone Masters. Call them in plains biomes; each has one level 50 Pokémon holding its matching RLM stone: regional Ampharos, Flammiko, regional Dragon Mawile, regional Poison Mawile or Wamek.

Mega Showdown is also required for Mega Evolution. Teams use fully qualified held item IDs (for example `@ rlm_megas:flammikite`) and `battle.gimmicks: ["mega"]`. RLM stones still exist without Mega Showdown and remain held, but Mega Evolution is disabled.

Admin test: `/cobblemontrainers spawn cobblemonrlm:mega_trainers/flammiko`, then `/cobblemontrainers debugai`. Check transformation on the first turn. External item support is implemented in the [trainer parser](https://github.com/matheo-1712/cobblemon-trainers/blob/master/common/src/main/kotlin/matheo1712/cobbletrainers/parser/ShowdownTeamParser.kt).
