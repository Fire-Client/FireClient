---
title: "Troubleshooting"
description: "Follow practical checks for launch failures, missing mods, account problems, server connections and badge API errors."
group: "Reference"
order: 23
---
Start with the exact error and the selected instance. Make one change at a time so you can tell whether it helped.

## The game will not launch

1. Open **Play** and inspect the final lines of game output.
2. Confirm the selected Minecraft version, loader and Java runtime.
3. Try a new Vanilla instance as a baseline.
4. If Vanilla works, disable recently added mods and check their dependencies.
5. Use the **Performance** health checks for Java and memory configuration.

Keep the error text. Reinstalling everything before reading it can hide the useful evidence.

## A mod is missing or crashes

Check all three: **Minecraft version**, **loader**, and **required dependencies**. A mod in a different instance's folder will not load. Use the folder shortcut for the instance you are actually launching.

For a failure after updates, review the changed mods and restore a compatible version. Back up a world before opening it without a content mod it previously used.

## Right Shift does nothing

Confirm that the matching FireClient Fabric or Forge mod is installed and enabled. Check Minecraft's keybindings for conflicts. Stock Minecraft and unsupported version/loader combinations do not contain the menu.

## Sign-in succeeds but the server rejects me

Choose the correct Microsoft account and confirm it owns Minecraft Java Edition. An offline profile cannot authenticate to an online-mode server. Reconnect after switching accounts.

## Windows warns about the installer

Check the source, the release's verification information and the [published SHA-256](verify-download.md). If anything differs, stop and download again from the official release. See [Download safety](safety.md).

## Friends cannot join a hosted server

Confirm Paper reports **Running**, then test a connection from the same computer and another device on your network. Outside access also depends on the firewall, router and network provider. See [Servers and hosting](servers.md).

## The badge API test fails

| Result | Check |
| --- | --- |
| 404 / no route | The presence module is missing from that WordPress site, or the base URL is wrong |
| 401 | Supply the configured public API key |
| 403 | The key is invalid, rotated or revoked |
| 429 | Wait for the rate window to reset; reduce request frequency |
| 503 | The API is disabled or its storage is unavailable |
| Timeout | Check the connection, domain and host/CDN rules |

Use the **base URL**, ending in `/wp-json/fireclient/v1`, in launcher settings. The [API reference](presence-api.md) explains the endpoints and response shapes.

## Ask for help

Include your FireClient build, operating system, Minecraft version, loader, the last relevant error and the steps that trigger it. Use [Support](community.md). Remove tokens, account files, private server addresses and other sensitive details before sharing logs.
