# Local client data

Direct, launcher and Steam startup use `~/.haven/HafenGo-data/hafengo.db` for local game records. A shared lock coordinates migration across client windows.

Previous versions kept separate archives under each installation: for example, `bin/HafenGo-data/` for a direct launch, `game/HafenGo-data/` under the launcher installation or `HafenGo-data/` under the Steam game folder. Some earlier builds wrote loose records under `data/`.

## What's in hafengo.db

| Feature | Saved data |
| --- | --- |
| Village and building | Surveys and plans, construction progress, house and room associations, and names assigned to objects |
| Fields and pens | Boundaries, planting and harvest progress, queue and pause state |
| Scouts and exploration | Walking and scout routes, sample markers and quality, discovered world edges, Thingwall visits, cave levels and learned radar icons |
| Cupboards and stockpiles | Known contents, assigned cupboard icons, item pictures, materials and colors |
| Production and quality | Timer list, cheese aging records and quality observations |
| Game Journal and Action Search | Favorites, plant discoveries and Action Search data |
| Starfalls | Observations and triangulation |
| Cookbook | Personal observations, the manually imported book and downloaded catalogues for each source and world |

Field and pen records remain separate by account, world and character. Walking and scout routes are saved separately by account, character, and world. Sample markers are shared within the world. Preferences, including script settings, stay in `~/.haven/HafenGo-prefs.xml`.

## Migration, maps, exports and logs

On first launch after the rename, the client copies settings from `Hearthborn-prefs.xml` if `HafenGo-prefs.xml` does not yet exist. The client rereads the new XML and compares every old setting before removing the old file. If both XML files exist and the new file is missing an old value or has a different value, the client retains the old file and uses the new one. After the old XML is gone, the client removes its lock file if it is empty and available.

On first use after updating, the client imports supported game records and retires each legacy file after comparing it with the committed database entry. Files with conflicting or unreadable data and historical backups are kept. Cookbook archives are imported when the cookbook opens. Close older client windows before opening the same profile in the updated client.

The shared map cache, exports and logs are stored separately from `records/`. Exporting or sharing plans creates `claim-plan-*.html`, `claim-plan-*.xlsx` or `claim-plan-*.hbplan` files in `HafenGo-data/exports/`. When run directly, the client stores ordinary logs in `bin/logs/` by default.

### Importing older installations

On first use the client checks known previous folders and the working folder of the current installation. Installations in a custom Steam library are also checked when run from there. For an older standalone folder that the client cannot find, start the launcher with `--import-data=/path/to/HafenGo-data`.

The client validates old archives and imports their records. Existing values take precedence. Supported maps, including cupboard observations and pictures, gain missing entries. Differing originals are kept in `records/legacy/conflicts/` and source folders remain available. Each source is imported once.

Launcher builds with automatic launcher updates use a separate cache for the downloaded launcher code. Settings, working records and map data keep their existing paths.
