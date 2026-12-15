---
title: "Find, install and update mods"
description: "Use FireClient Content to discover compatible Modrinth mods, manage installed files and review updates."
group: "Launcher"
order: 9
---
Choose the target **instance**, **Minecraft version** and **loader** before installing a mod. A Fabric mod and a Forge mod are not interchangeable.

## Discover a mod

1. Open **Content → Discover** and choose **Mods**.
2. Search for the project you need.
3. Check its supported game version, loader and dependencies.
4. Install the compatible release into the selected instance.

![FireClient Modrinth mod discovery](assets/screenshots/mods.webp)

## Manage installed mods

Open **Content → Installed → Mods** to inspect the collection. Toggle a mod off when diagnosing a problem, or use the available remove action when you no longer need it. Close Minecraft before changing files it is using.

Use **Import .jar** for a local mod file. Check its source and compatibility first; importing a file does not make it compatible with your loader.

## Review updates

1. Select **Check for Updates**.
2. Review available versions and changelogs.
3. Update one mod, or use **Update All** for the selected compatible updates.
4. Launch the instance and check that the world loads correctly.

FireClient matches tracked installed files with Modrinth using file hashes. An unmatched local mod may need to be updated manually. See [Privacy](privacy.md) for the network services involved.

## Modpacks

Install a modpack into its own instance. Packs often pin dependencies and loader versions, so updating individual components can break the combination chosen by its author.

## If a mod fails

Start with [Troubleshooting](troubleshooting.md). Check the missing dependency or incompatibility named in the game log before changing memory settings. Keep a copy of important worlds before removing content mods.
