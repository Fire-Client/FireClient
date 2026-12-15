<p align="center">
  <a href="https://fireclient.org/">
    <img src="assets/readme-cover.png" alt="FireClient — Minecraft, your way" width="1000">
  </a>
</p>

<h1 align="center">FireClient 2.3.3</h1>

<p align="center"><strong>Minecraft, your way.</strong><br>Versions, mods, worlds and servers in one launcher.</p>

<p align="center">
  <a href="https://fireclient.org/download/"><strong>Download FireClient</strong></a> &nbsp;·&nbsp;
  <a href="https://fireclient.org/">Website</a> &nbsp;·&nbsp;
  <a href="docs-src/content/index.md">Documentation</a> &nbsp;·&nbsp;
  <a href="https://github.com/Fire-Client/FireClient">Repository</a> &nbsp;·&nbsp;
  <a href="https://fireclient.org/support/">Support</a>
</p>

<p align="center"><sub>Documentation edition 2.3.3 · Created by FirePDX and Sajjad Ahmed</sub></p>

---

FireClient brings Minecraft instances, Modrinth content, skins, local server hosting and game controls into one workspace. This repository contains its documentation, website assets and project information.

## Start playing

1. **Download.** Choose an available package for your operating system on the [official download page](https://fireclient.org/download/). Check the version and requirements shown there.
2. **Set up.** Open FireClient and add your account. Microsoft sign-in with a Minecraft entitlement is required for servers that authenticate Minecraft accounts; offline profiles have different server access.
3. **Create an instance.** Choose a Minecraft version and loader, install compatible mods if you want them, then launch.

[Installation guide](docs-src/content/installation.md) · [First launch](docs-src/content/first-launch.md) · [Verify your download](docs-src/content/verify-download.md)

## A closer look

**Your launch, at a glance.** Select an instance, follow the launch progress and inspect game output from the Play workspace.

<p align="center">
  <a href="assets/screenshots/play.webp"><img src="assets/screenshots/play.webp" alt="FireClient Play workspace with launch controls, instance details and game output" width="1000"></a>
</p>

<table>
  <tr>
    <td width="50%">
      <a href="assets/screenshots/mods.webp"><img src="assets/screenshots/mods.webp" alt="FireClient browsing mods from Modrinth" width="480"></a>
      <br><strong>Find your next mod.</strong><br>Discover compatible content and manage what each instance uses.
    </td>
    <td width="50%">
      <a href="assets/screenshots/cosmetics.webp"><img src="assets/screenshots/cosmetics.webp" alt="FireClient Cosmetics workspace with a 3D character preview" width="480"></a>
      <br><strong>Make it yours.</strong><br>Preview skins and capes alongside your character in 3D.
    </td>
  </tr>
</table>

<details>
<summary><strong>See instances and local server hosting</strong></summary>

<table>
  <tr>
    <td width="50%">
      <a href="assets/screenshots/instances.webp"><img src="assets/screenshots/instances.webp" alt="FireClient Instances page with Minecraft versions and loader filters" width="480"></a>
      <br><strong>Keep setups separate.</strong><br>Organize Minecraft versions, loaders and modpacks in dedicated instances.
    </td>
    <td width="50%">
      <a href="assets/screenshots/hosting.webp"><img src="assets/screenshots/hosting.webp" alt="FireClient Host Server workspace with local server controls" width="480"></a>
      <br><strong>Run a local server.</strong><br>Manage a PaperMC server, its console, plugins and world settings.
    </td>
  </tr>
</table>

</details>

[Explore the launcher tour](docs-src/content/launcher-tour.md) · [View the website gallery](https://fireclient.org/screenshots/)

## Build your setup

| What you want to do | Where to start |
| --- | --- |
| Play a different Minecraft version or loader | [Versions and instances](docs-src/content/versions-profiles.md) |
| Find mods or update your collection | [Mods and Modrinth](docs-src/content/mods.md) |
| Change textures, lighting and effects | [Resource packs and shaders](docs-src/content/resource-packs-shaders.md) |
| Set up your skin, cape or in-game display | [Skins and cosmetics](docs-src/content/skins.md) · [HUD](docs-src/content/hud.md) |
| Join multiplayer or host locally | [Servers](docs-src/content/servers.md) |
| Tune memory or diagnose a failed launch | [Performance](docs-src/content/memory-performance.md) · [Troubleshooting](docs-src/content/troubleshooting.md) |
| Connect a server integration to badge presence | [Presence API](docs-src/content/presence-api.md) |

## Find an answer

- **New to FireClient?** Read [Download](docs-src/content/download.md), [Installation](docs-src/content/installation.md) and [Accounts](docs-src/content/accounts.md).
- **Keeping things current?** See [Updater](docs-src/content/updater.md) and [Release notes](docs-src/content/release-notes.md). The download page and published release assets determine which builds are available.
- **Looking after your files?** See [Files and folders](docs-src/content/files-folders.md), [Worlds](docs-src/content/worlds.md) and [Privacy](docs-src/content/privacy.md).
- **Need a hand?** Start with [Troubleshooting](docs-src/content/troubleshooting.md) or [Support](https://fireclient.org/support/). Include your operating system, launcher version, Minecraft version, loader and steps to reproduce the problem. Remove tokens and personal information from shared logs.

## Working on the documentation

Edit the Markdown in `docs-src/content/` and source media in `docs-src/assets/`. Generate the site from the repository root:

```sh
python -m pip install -r requirements.txt
python build.py
python -m http.server 4173 --directory site
```

Open <http://localhost:4173> to review the generated pages. Keep screenshots descriptive, links relative where possible, and version notes tied to an identifiable release. The generated `site/` directory is the publishing output.

## License and credits

FireClient is proprietary. This repository provides documentation and project information; access to it does not grant redistribution rights. Read the [license](LICENSE) for the terms covering FireClient-authored code, binaries, artwork and branding.

Parts of FireClient derive from Justice Launcher. The upstream source has no published license; FireClient's license does not grant rights to upstream or third-party components. See [third-party and upstream terms](LICENSE).

Created by **FirePDX** and **Sajjad Ahmed**. FireClient is an independent project and is not affiliated with or endorsed by Mojang or Microsoft. Minecraft and other third-party names and marks belong to their respective owners.

<p align="center"><sub>FireClient · Minecraft, your way.</sub></p>
