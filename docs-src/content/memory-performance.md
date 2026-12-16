---
title: "Memory and performance"
description: "Use FireClient health checks and controlled changes to tune Java memory, mods and graphics settings."
group: "Launcher"
order: 13
---
## Start with a baseline

Launch the same world, stand in the same place and compare settings under similar conditions. Change one setting at a time. Results depend on hardware, Minecraft version, mods, shaders and the world itself.

## Check the setup

Use the **Performance** page to review Java, memory and the available hardware or configuration checks. Resolve an incorrect Java runtime or missing mod dependency before trying to solve the problem by allocating more RAM.

## Set a memory budget

The memory setting controls Java's maximum heap. Leave room for the operating system and other applications. More allocated memory is not automatically better, and large modpacks may need different settings from Vanilla.

Use the recommended requirements of your modpack as a starting point, then observe actual usage and pauses. The launcher's presets are a convenience, not a benchmark guarantee.

## Graphics and mods

Reduce render distance or shader quality first when the GPU is struggling. For optimization mods such as Sodium, Lithium, Entity Culling or FerriteCore, confirm the exact Minecraft version and loader on the project's page before installing.

Use [Content](mods.md) to keep the selected instance's collection manageable. Check FPS and memory in Minecraft's debug screen before and after each change.
