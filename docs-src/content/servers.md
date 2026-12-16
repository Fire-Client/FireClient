---
title: "Servers and local hosting"
description: "Save multiplayer connections and manage a local PaperMC server with FireClient."
group: "Launcher"
order: 12
---
## Join a server

Open **Servers** to save a connection, check latency and join using your selected instance. The Minecraft version must be compatible with the server. Online-mode servers require an authenticated Minecraft Java account.

## Host a PaperMC server

The **Host Server** workspace organizes local hosting into five areas:

| Tab | Purpose |
| --- | --- |
| Overview | Check runtime status and start or stop the server |
| Console | Read server output and enter supported commands |
| IP & Domains | Review connection information and configured addresses |
| Plugins | Manage plugins compatible with the installed Paper version |
| World & Settings | Review world and server configuration |

![FireClient local server hosting workspace](assets/screenshots/hosting.webp)

Wait until the status is **Running** and Paper reports that startup has completed. A process starting is not the same as a server being ready for players.

## Test connections in order

1. Connect from the computer running the server.
2. Try another device on the same network.
3. Test outside access only after local connections work.

External access depends on the firewall, router and network provider. FireClient does not automatically configure your router, and port forwarding alone may not work behind carrier-grade NAT. Use only the network setup you intend to expose.

## FireClient badges

The FireClient bridge can use the [presence API](presence-api.md) to display reported badge information. A shared public key is an integration setting, not proof that a player owns an account or should receive server permissions.
