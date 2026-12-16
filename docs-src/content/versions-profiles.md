---
title: "Instances, loaders and Java"
description: "Keep Minecraft setups separate, choose a compatible loader and let FireClient manage the required Java runtime."
group: "Launcher"
order: 8
---
## Create a separate setup

An **instance** keeps a Minecraft version, loader and its game files together. Use separate instances for Vanilla, a modpack and a setup you are testing. Always check the selected instance before installing content.

![FireClient instance library with loader filters](assets/screenshots/instances.webp)

## Choose a loader

The launcher exposes Vanilla, Fabric, Forge, NeoForge and Quilt options. Available versions and compatible mods depend on the loader you choose.

| Choice | Use it for |
| --- | --- |
| Vanilla | Unmodified Minecraft and a clean troubleshooting baseline |
| Fabric / Forge | Mods built for that exact loader and game version |
| NeoForge / Quilt | Projects that explicitly list the selected loader |
| Modpack | A curated setup with its own pinned requirements |

FireClient's in-game menu, wardrobe and badges require a matching FireClient mod build. Fabric or Forge support in the launcher does not mean every Minecraft version has that integration.

## Java

FireClient can download the runtime needed by the selected Minecraft version. If launch fails, use the Performance health checks and game log to confirm the actual Java path and version. A custom Java override can prevent the launcher from choosing the appropriate runtime.

## Keep experiments separate

Create a fresh instance before trying a different loader or a large modpack. Back up important worlds before opening them in a different Minecraft version or changing content mods. Use the instance folder shortcut to locate the correct files.
