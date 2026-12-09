# HafenGo

An independent Haven & Hearth client with a customizable interface and tools for production, village management, and exploration. Available in English and Russian.

[Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3842051953) · [Standalone launcher](https://github.com/Jagy2014/HafenGo/releases/latest) · [Changelog](changelog.md)

![HafenGo character selection screen](images/buymeacoffee-bottom.png)

## Features

### 🎛️ Interface & controls

- [Redesigned interface](features/interface.md)
- [Game Journal](features/game-journal.md)
- [Trees and bushes](features/plant-display.md)
- [Keyboard shortcuts and item transfers](features/controls.md)
- [Redesigned Action Search](features/action-search.md)
- [Sky](features/sky.md)

### ⚙️ Production & management

- [Cookbook](features/cookbook.md)
- [Integrations](features/integrations.md)
- [Quality Roster](features/quality-roster.md)
- [Cattle Roster](features/cattle-roster.md)
- [Crop fields](features/fields.md)
- [Village & Claim Planner](features/claim-plan.md)
- [Cheese Production Assistant](features/cheese.md)
- [Automatic Timers](features/timers.md)
- [Storage & Production Visibility](features/storage.md)
- [Automation & Xtensions](features/scripts.md)
- [Building designer](features/building-designer.md)
- [Milking and shearing](features/livestock-scripts.md)

### 🗺️ Navigation & exploration

- [Scout](features/scout.md)
- [Improved Pathfinding](features/pathfinding.md)
- [Map in a separate window](features/map-window.md)
- [Map integrations and exports](features/mapping.md)
- [Session Trail](features/session-trail.md)
- [Map Icons & Display Settings](features/map-icons.md)
- [Meteorite Triangulation](features/meteorite.md)

### ⛏️ Mining & combat

- [Reimagined Minesweeper](features/mining-safety.md)
- [Combat Assistance](features/combat.md)

## Getting started

HafenGo is an unofficial custom client for Haven & Hearth. It is installed with its **launcher**, which has Java 22 built in, downloads and checks the client, and offers updates.

1. Open the [latest release](https://github.com/Jagy2014/HafenGo/releases/latest) and download the launcher archive for your system: `hearthborn-launcher-windows-x86_64.zip`, `hearthborn-launcher-macos-aarch64.zip` (Apple Silicon), `hearthborn-launcher-macos-x86_64.zip` (Intel Mac) or `hearthborn-launcher-linux-x86_64.zip`.
2. Unpack the **whole archive** into a folder and start `HafenGo.exe` (Windows), `HafenGo.app` (macOS) or `HafenGo/bin/HafenGo` (Linux). The first start downloads the client, about 100 MB.

The launcher is **not code-signed yet**, so the system warns you the first time. On Windows click **More info → Run anyway**. On macOS Control-click the app, choose **Open**, then **Open** again; if macOS still refuses, run `xattr -dr com.apple.quarantine HafenGo.app` in Terminal once.

The launcher does not update itself: when a newer launcher exists, it tells you once and its **New launcher…** button opens the download page. Client versions and game data are stored separately (`%LOCALAPPDATA%\Hearthborn` on Windows, `~/Library/Application Support/Hearthborn` on macOS, `~/.local/share/hearthborn` on Linux) and stay when you replace the launcher.

## Documentation

Start with the [interface](features/interface.md), [controls](features/controls.md), or [automation](features/scripts.md).

## Privacy

Map uploads and food contributions are optional. When enabled, the client sends the selected data to the configured service. Public services can display contributed data to other players. The [integrations guide](features/integrations.md) describes what each switch shares.

## Support development

[Support HafenGo on Buy Me a Coffee](https://buymeacoffee.com/hearthborn_client).

## Credits and license

HafenGo is an independent project based on the Haven & Hearth client. Original game and client credits belong to their respective authors. Refer to the upstream client for its original license terms.

## Screenshots

A quick look at HafenGo's interface and tools. Click a feature name for the full guide.

| [Customizable interface](features/interface.md) | [Village & claim planning](features/claim-plan.md) |
| --- | --- |
| ![Customizable HafenGo interface](images/widgets.png) | ![Village planner](images/claim%20plan.png) |
| [Quality Roster](features/quality-roster.md) | [Map icons & display settings](features/map-icons.md) |
| ![Quality Roster](images/quality%20raster.png) | ![Map tools](images/map-settings.png) |
| [Cheese production](features/cheese.md) | [Automation & Xtensions](features/scripts.md) |
| ![Cheese production chart](images/cheese.png) | ![Xtensions menu](images/xtensions%20menu.png) |
| [Cheese aging on racks](features/cheese.md) | [Cupboard contents](features/storage.md) |
| ![Cheese racks and aging stages](images/cheese%202.png) | ![Item icons above cupboards](images/cupboard-info.jpg) |
| [Day and night sky](features/sky.md) | [Moon and stars](features/sky.md) |
| ![Night sky with the full moon](images/sky.png) | ![The moon in another phase](images/sky%202.png) |
