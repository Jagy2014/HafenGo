# Changelog

All notable changes to **HafenGo** are listed here, newest first.

## v1.8.1

- Local map: open your map in a browser from Settings > Local map. Import a .hmap file or export map data as .hmap, the current segment as PNG, or all saved tiles as a ZIP.
- Construction materials: materials outside the plan appear under Unknown type. The amount suggested when recording a material takes this remainder into account.
- Kitchen ovens receive a number after lighting. The timer list shows that number even when the oven window is closed.
- The option to refill curiosities from inventory is available in both the character sheet and the separate study report.

## v1.8.0

- Open your explored world in a browser with Open local map. It reads terrain and markers saved by the client and works without Docker, an upload or a map account.
- Search saved markers across areas. The map opens at your character when their position is known. Use Find me to return, or jump to the Ring of Brodgar on an aligned map. Mouse-wheel zoom is smoother on macOS.
- Toggle the grid, natural resources, Thingwalls, quest givers, personal and village claims, provinces and marker names. Saved objects use their map icons, and personal flags keep their colors.

## v1.7.9

- Use Send map to upload previously explored surface terrain to a custom MapV4 server. The server requests the tiles it still needs. The completion message also counts tiles that could not be placed without a full neighborhood.
- Automatic and manual map uploads skip the character creation room.
- The village plan now has its own Save button in integration settings.

## v1.7.8

- Map upload errors now show the HTTP status, request method and operation (for example, HTTP 403 · POST /gridUpdate). You can share a screenshot without revealing your personal upload link.
- Map and cookbook settings now have separate Save buttons. Custom mapper links can be pasted with a leading list dash, and connection messages identify the map server without assuming it is Hearthworld.
- Fixed modifier keys getting stuck when switching away from the game, including Alt after Alt+Tab on Windows.

## v1.7.7

- Custom mapper now accepts HTTP upload links for self-hosted private maps. The link stays selected after you save and reopen the settings.
- Walk here now plans a route around loaded fences and palisades when you select a distant destination on the map.

## v1.7.6

- The construction material plan groups wood, stone and metal by type. Inventory deliveries are counted automatically. Use Account to set the total for a material or record an unknown type. Completed groups collapse and can be reopened for corrections.
- Crop-stage labels align to screen pixels as the camera moves. Barrel and furnace labels are more compact.
- Approaching within 15 tiles dismisses the pointer for a new wrecking ball. Numbered wrecking balls no longer trigger the pointer.
- Surface map uploads now handle bullgrass and volcanic terrain next to known surface tiles.
- Russian gem tooltips use shorter names and distinguish the chance of opening another slot from the attribute bonus. Star Shard tooltips explain how to apply a shard and its one-use limit per item.
- The changelog at login shows the latest release. Opening it from the menu shows the full history.

## v1.7.5

- Fixed a crash on macOS Retina displays when the changelog opened at startup. Long documents now render in visible strips as you scroll.
- Custom mapper now accepts HTTP and HTTPS links to self-hosted map servers. Pasting a link with a /client/ path or an upload key keeps the custom provider selected, including after saving and reopening settings.

## v1.7.4

- Moving with object radii visible is smoother. Loading distant terrain no longer rebuilds stationary rings, and ground shading updates by map grid.
- The deep-ocean scout can sail past a boar or another land animal on the bank while the boat is in deep water.
- The Game Journal lists trees, felled logs, boards and wood blocks, with timber yields by tool and links between plants and their biomes. The bush, rock and biome catalogs have also been expanded.

## v1.7.3

- **Reworked the building designer.** Use the arrows to browse structures and saved designs, try random material combinations, and save your favorites under **My designs**. The magnifying glass picks up materials from a finished structure, including another player’s. Choose **Apply to all of this type** and every structure of the selected type will appear in that design for your character until you choose **Restore original appearance**.
- **Palisades and brick walls.** The designer lets you choose bark and wood separately for palisades, and brick and foundation stone separately for brick walls. The game ignores these choices when building a fence. Use **Apply to all of this type** to change how the fences look to you.
- **Fish butchering.** Shift-click the script to butcher fish from your inventory and creel, then sort fillets and roe into nearby cupboards with matching icons. Your character follows the aisles and can open a neighboring cupboard to reach one in a corner.
- **Cellar digging.** When your inventory fills up, your character unloads stones into a stockpile away from the digging spot. If a boulder is still on the ground, your character returns to it and resumes chipping.
- **Auto-drink while destroying objects.** If fatigue interrupts the Destroy action, your character resumes destroying the same object after drinking automatically.
- **Recipe search by item.** Recipes that require the exact material appear first, followed by recipes that accept any material in its category. Opening a recipe keeps the results in order. Closing the window clears the ingredient filter.
- **Minimap.** Hovering over a paved tile shows its surface tooltip again.

## v1.7.2

- **Auto-drink.** Grape juice drinking stops at full stamina even when the Destroy cursor remains active after breaking a boulder. If drinking interrupted mining, the client resumes on the selected tile or area.
- **Harvesting.** Harvesting resumes after a drink, both in the field script and when selecting an area with the native right-click action. If the server misses the drink command, the script retries using a vessel.
- **Field management.** You can delete empty and configured fields. Deleting a configured field asks for confirmation. The client warns if the selected plot duplicates another field or shares any of its tiles. Neighboring fields can still meet at their edges.
- **Foot scout.** The scout remembers which side it chose and keeps following a fence or ledge to look for an opening, even beyond 32 tiles.
- **Cliffs.** A narrow highlight marks cliff edges, and assisted pursuit stops at the edge. You can turn the highlight off in graphics settings.
- **Wrecking ball.** The placement preview for a carried wrecking ball starts rotated by 180°. Collision outlines show the ball and nearby fences. If the preview overlaps a fence, the client tries to shift it clear.
- **Map.** Fixed a case where the destination map stayed black after traveling via a Thingwall.
- **Tooltips.** Building tooltips show the name and quality. Hold Shift to see materials and the building designer shortcut: Option + left-click on macOS, Alt + left-click on Windows and Linux. The *Drink, and be Merry* buff now has a Russian translation and a correctly sized title.
- **Inventory.** Egg hatching progress now appears in the lower corner of the slot.

## v1.7.1

- Hand equipment. Choose a one-handed sword or a round shield in the hand equipment menu to equip both when available. The client also recognizes more weapons, including slings, daggers and throwing axes.
- Fixed text rendering for Windows players. Item quality and stack counts, equipment bonuses and character stats now render at the window’s display scale.
- Strengthened the black outline on barrel and furnace labels. Furnace numbers, quality and countdowns now use the same font size. On shields and other armor more than one slot tall, protection values now appear at the bottom left of the item.
- The Drink action and auto-drink now respect **Drink grape juice first**. When enabled, the client prefers juice and can refill from a barrel, winepress or bucket. When disabled, the client drinks water or tea and refills with water only. Only empty vessels are filled. A separate setting stops juice drinking at full stamina.
- The **Press** button in the winepress now sits below the slots when the inventory is enlarged.

**For Windows players:** I haven’t tested these changes on Windows yet. Please try playing with **Smooth text** on, then off. Fully close and restart the client after each change. If something broke or any text still looks blurry, please let me know in the [HafenGo Discord](https://discord.gg/kB2rDmARsu). A screenshot and whether smoothing was on would help.

## v1.7.0

HafenGo now includes the Controlled Solstice update from the official Haven & Hearth client.

- Inventory sorting. Shift + right-click an empty slot in your backpack or cupboard to sort by quality or by type. Sorting by type also orders items by quality within each type. Existing stacks stay together.
- Vessel contents in transport. Hover over a barrel or demijohn in a knarr’s cargo hold or in a wagon to see its contents, quantity and quality.
- Game news in Russian. When HafenGo Wiki publishes a Russian translation of a game update, the character selection screen shows a link to the article.
- Login screen. World status appears in the upper-right corner. An outage notice and Loftar’s comment appear below “Loading…” only when the selected world is unavailable. Connection errors have a contrasting background, and the gold login button reads “Войти” in Russian.
- Closing the client. Fixed a false “ui thread failed to terminate” warning during normal shutdown.

## v1.6.7

- The login screen shows each world's status. When a world is down, its status and the operator's comment update while you wait.
- Choose separate circle and ground tile colors for mining supports, beehives, troughs and mound beds. Each color has its own reset button.
- The building journal lets you forget several numbered structures at once, including their timers and quality records.
- Inspect a built structure's materials with the magnifier in the building design menu.
- The Steam launcher uses the HafenGo icon in the macOS Dock.

## v1.6.6

- Separate Steam statistics. Both primary and additional Steam windows identify as HafenGo-Steam. Standalone launches identify as HafenGo.
- Market tour. Visit barter stands and refresh their offers in search. The client recognizes the known market plaza and lets you select an area at other markets.
- Walk here is available on horseback. The minimap terrain now recovers after a failed road trip.
- A new script splits wood blocks in your backpack into branches.
- Open credos directly from the quest journal. Russian names for quest items and rocks now match their inventory names.

## v1.6.5

- **Travel.** Alt + right-click (Option + right-click on Mac) on ground or water to choose Walk here or Sail here. Add another destination while sailing to queue the next leg. Nearby walking routes use live terrain to find a way around obstacles.
- **Scouts.** Pause a boat scout to steer manually while the red trail keeps recording. Stop ends the recording. A looping scout tries a wider detour through deep water before rejoining the edge ahead. The shallows scout and Sail here can pass bank animals, including adders, through a deep channel.
- **W16.2 map.** Grid coordinates start at the Ring of Brodgar. Right-click the centering button to find the Ring. The coordinate grid can be toggled in map settings.
- **Barter stand search.** Open a stand to record its goods, prices and location in Container Search. Walk to a selected stand and use the arrow above it to pick it out at a crowded market.
- **Cookbook.** The Seen tab records food separately for each character and world when you open a cupboard. Meat dishes show their full names.
- **Journal and village.** Curiosities, skills, buildings and vehicles update from HafenGo at login and remain available from the local cache. Map uploads can go to both public and private HafenGo maps. Choose your village plan and recipe destination independently.
- **Farming.** Field harvesting stores beet leaves in leaf stockpiles. Drying frames and tanning tubs are recorded at the start of their respective runs. Smoke sheds have timers, and chicken coops and rabbit hutches show missing feed or water.
- **Interface.** Show movement speed below FPS and ping. The regular interface stays visible during combat. Use Alt + Space to switch to mini mode. The water meter counts spring water in a filled glass jug.

## v1.6.0

### Travel and scouting

- **Travel to a point.** Right-click the world map and choose **Sail here** or **Walk here**. For a destination in unexplored territory, the character heads for a reachable edge and updates the route as new terrain appears. When walking around obstacles, the client combines clear tiles into straight legs of up to 16 tiles. Boat trips show an estimated arrival time. Pause sailing and resume from a different position.
- **Explore uncharted areas.** Scouts can seek out unexplored areas by boat or on foot. Start land frontier exploration on horseback to ride it. The scout monitors the horse’s stamina and hunger. On foot, scouts drink when stamina drops and run when fleeing an animal.
- **Boat navigation.** Boats prefer deep water and can pass animals on the bank where the river has a deep channel. Water scouts and **Sail here** give visible walruses a 12-tile buffer outside the red danger circle. When attacked, **Sail here** offers peace, tries to escape pursuit, then attempts to resume around the attack site. The shallows scout handles wide reed beds better.
- **Logout options.** Point-to-point routes can log out on arrival. The shallows scout and frontier exploration modes have separate options to log out on an automatic stop. Stopping manually keeps the character in game.
- **World map.** Fixed map saves when two client windows explore at the same time. Travel trails are saved per character and world. Scroll to zoom around the cursor while the map continues to follow your character.

### Combat and character

- **Improved animal auto-combat.** The client now activates a suitable maneuver from your active school. It chooses defensive moves based on the number of copies equipped, initiative cost, and openings left after the move. In **Character Sheet → Martial Arts & Combat Schools**, save your unarmed and sword setups in separate slots.
- **Unarmed school.** Put **Punch** first, then add **Left Hook** and **Haymaker**. For defense, equip **Regain Composure**, **Sidestep**, and **Flex**. Add **Artful Evasion** once learned. Use **Chin Up** as your maneuver.
- **Sword school.** Equip **Chop** to attack and either **Low Blow** or **Take Aim** to gain initiative. Add **Sideswipe** if learned: it hits yellow openings without spending initiative. Use the same defensive moves as the unarmed school. Choose **Parry** as your sword maneuver, or **Shield Up** if you carry a shield.
- **Initiative and knockouts.** Both sides’ initiative points appear above the opponent. Combat settings let you choose what to do after a knockout.
- **Combat school and skills.** Locked combat moves have their own tab, with tooltips listing animals you can learn them from. The skill table shows learned, available, and locked skills and the order of their prerequisites. Right-click the health bar to open the character’s wounds.

### Farming, storage, and study

- **Fields and livestock.** Enable best seeds first and select the whole field once. The client sows the highest-quality seeds in your inventory first, then moves on to the next quality. It skips stacks with too few seeds to plant one tile. The shearing script looks for shears first, then picks the sharpest available cutting tool.
- **New cupboard search.** The client remembers the contents of cupboards you have opened. Choose **Xtensions → Container search** and enter part of an item name to see the quantity and quality in each cupboard, along with the distance in tiles when its location is known. You can mark matching cupboards with arrows. If you named the house in the Village Journal, the **House** column shows that name, with the floor alongside it when known. By default, the search shows nearby cupboards. Clear **Only nearby** to search all recorded cupboards in this world. Click a result to highlight the cupboard or its house when in view.
- **Hide processing.** When hanging hides or loading tanning tubs, the character chooses empty frames and tubs and approaches them from the aisle.
- **Curiosities.** The Study window can refill from character inventory after the study desk has had a chance to fill empty slots. The realm tooltip shows the learning-point bonus from studying curiosities on a single line.
- **Cookbook.** The HafenGo Cookbook syncs independently of the map. The client syncs recipes with the service on login. To also send food to your Dafels cookbook, enter its separate upload link.

### Interface and saved data

- **Opening a second window in Steam.** Starting HafenGo from Steam now opens the launcher first. Click **Play** to open the first client. For a second client or more, click **Play** again in the same launcher. You can also view client logs and open the HafenGo data folder there.
- **Character menu.** The personal claim button opens the personal, village, and province boundary switches. Equipment and the character sheet are available beside it. Favorite and recent actions are saved per character.
- **Data storage.** The client now keeps fewer files in the HafenGo data folder.
- **When the Haven & Hearth website is unavailable.** As long as the game server is reachable, the client can keep running using bundled resources and its local cache. This helps on the character selection screen and during combat. An image or effect that is missing from your computer may be temporarily unavailable.
- **Translation.** Russian names for dried and roasted fish fillets now reflect the species. Barrel, demijohn, and cistern contents keep their labels after opening.

## v1.5.2

- **Share with HafenGo.** If an upload is still off, the client can offer to share surface maps and food observations with HafenGo when you enter W16 or W16.2. Choose either or both and confirm with Share. The invitation includes links to both websites and an option to hide it permanently.
- **Inspect and building designer.** Left-click with Inspect to check quality as usual. Hold Alt (Option on Mac) while left-clicking a supported structure to open the designer with its original materials.
- **Russian map translation.** The Garefowl icon now shows the Russian name «Бескрылая гагарка».
- **Map.** The surface grid skips black and unexplored areas. While you are aboard a supported boat, a red top-down boat marker replaces your player arrow and turns with the vessel.

## v1.5.1

- **Building designer.** Preview colors and materials on supported structures, or left-click a built structure with Inspect to load its appearance. The designer lists how much of each material to use. Construction signs can save a material plan and track progress in a side panel.
- **Village Journal.** Start a survey manually from the journal. Scan with a small widget, pause outside your claim, and resume when you return. Fixed the plan window getting stuck on close.
- **Trees and bushes.** An optional filter shows stumps once your character has collected the regular discoveries for that species.
- **Cookbook.** Browse grouped recipe variants, ingredients, update dates, and recorded satiation effects. Filter by W16, W16.2, or untagged recipes. Cooking and eating record food observations without hovering.
- **Map.** Use one HafenGo key for W16 and W16.2. One-time map uploads retry slow tile requests. Right-click Markers to cycle labels and markers, and hover for a tooltip below the pointer. The tile grid has a light line with a dark outline.
- **Radii and mining.** Toggle a group of coverage circles with Alt+left-click or one object with Alt+right-click. Added village banner coverage. Highlighted cave rock names appear immediately.
- **Other fixes.** Reduced map trail rendering work, kept lowered fence previews above ground, and fixed the action indicator for digging progress.

## v1.5.0

- **Second window in Steam.** Start HafenGo through Steam, click the HafenGo logo next to Discord on the login screen or choose **Open second window** in Options, and sign in to a second Haven & Hearth account. Please test that both windows can run at the same time and that the first keeps working after you close the second. Let us know your operating system and how both windows performed. If testing goes well, future versions of HafenGo will be released exclusively through Steam Workshop. On Apple Silicon, the JVM heap limit is 2 GB per window.
- **Cattle Roster:** Saved pens, grouping by species and sex, breeding scores based on your chosen traits, and indicators for the best candidates. Memorize all animals in a pen, select animals for slaughter, and optionally butcher each carcass. The client warns if young animals would be left without an adult female in the pen.
- **Integrations:** Configure HafenGo, Kami, Dafels, and compatible map services in one window, with separate map and food switches. Request a shared HafenGo key in the client. Automatic and one-time HafenGo map uploads include natural resources, Thingwalls, provinces, quest givers, and both claim layers.
- **Cookbook:** The built-in HafenGo catalogue includes search, favorites, W16 and W16.2 filters, and custom imports. Food planner uses the character's current food data. Top recipes suggests up to five learned recipes, and Balance highlights low base attributes.
- **Game Journal:** Available to everyone under Xtensions → Journals, with reference cards, curiosity comparisons, and skill prerequisite chains. You can also open a card from the map icon settings.
- **Map:** Nine cave overlays with adjustable opacity and alignment when using mineholes. Native claim layers appear on the map, including layers from imported .hmap files. W16.2 supports a local base map.
- **Crop fields:** The queue has its own list. Field settings can be edited while paused. Planting can take seeds from a barrel when the cupboard has none. Harvest-only jobs also return seeds to the barrel. Field cards record harvest and sowing quality.
- **Interface and shortcuts:** HafenGo's default shortcuts are similar to Ender's. Enable **Alternative keybindings** in the keybinding settings for a layout closer to Hurricane's. Action shortcuts can be rebound individually. Gestures for moving items between containers are fixed, and hotbar bindings are shared by both profiles. Added configurable letter shortcuts for the action menu and scale presets. The 4×4 grid and sidebar share the same actions. Inventory and world-object searches are available through Action Search and shortcuts.
- **Inventory and timers:** Bows and quivers show arrow counts. Transfer matching items by quality with Shift+Alt+LMB (highest first) or Shift+Alt+RMB (lowest first). Bulk transfers support Fine and Grand Study Desks. Burning dugouts display a countdown above the object and an entry in the timer journal.

## v1.4.3

- **Local data:** Steam, the launcher, and direct starts share separate record files in `~/.haven/HafenGo-data/records/`. Small saves update only the affected file. Existing ZIP records are migrated and checked byte for byte, with their world and character keys intact. Map caches, exports, and logs keep their existing paths.
- **Inventory:** Restored bulk weights such as `0.50` for salt on item icons. Shift+Ctrl transfers seed packets of the same crop together even when their quantities differ.
- **Stockpiles:** Hold Space to see the material name on stone piles whose contents the client has identified.
- **Account screens:** Added a Discord invite in the bottom-right corner at sign-in and character selection, moved server status to the top left, and aligned the saved account controls. The changelog text is easier to read, and the support tooltip now says HafenGo.
- **Crop fields:** Double-clicks work in saved fields and the container overview when the system supplies no usable interval. The seed cupboard stays open for the final count when no barrel needs to be visited.

## v1.4.2

- Fixed how custom map marker icons are stored. References to HafenGo-only icons could crash other clients when they opened a shared map. Existing markers are migrated to a compatible format.
- Consolidated separate local working files into a single archive in `~/.haven/HafenGo-data/`, shared by Steam, the launcher and direct starts. The client imports older records and leaves the original copies, map cache, exports and logs in place.
- Client settings and remembered cupboard icons, timers and stockpiles carry over when switching between Steam and the launcher. Settings use `HafenGo-prefs.xml`; the old XML and its unused empty lock are removed only after verification.

## v1.4.1

- **Quality Journal:** Add Quality ends server inspection after one reading. You can interact with the world normally as soon as the server clears the inspection cursor.

## v1.4.0

**Hearthborn is now HafenGo.** The client has a new Workshop image and login subtitle. Installation and data directories keep their existing names, so existing settings and plugin configuration carry over.

### Map and exploration

- The minimap expands in place. The expanded map has a shared frame around its view and marker list. On the minimap, **Markers** opens a movable, resizable window that remembers its position and size. The map toolbar uses readable icons and a green ring for active layers.
- Map terrain stays visible where possible while a new zoom level loads. Imported imagery loads separately from ordinary terrain. Map panning no longer sends character movement clicks, and terrain tooltips stay stable as you move the pointer.
- Incomplete map index entries can be rebuilt from the saved segment. Charted world borders remain visible after relogging. The map records both personal and village boundaries independently of the claim journal.
- Added optional ocean depth colors and controls for importing and publishing explored terrain, Thingwalls and provinces.
- The marker list groups Thingwalls and quest givers. Selecting a result shows its marker on the map. A detached list restores its contents, position and size after relogging.

### Scouts and fields

- Scout on foot, follow the shore or a compass heading, explore shallows with or without sampling, or follow either of the two ocean edges. Ocean voyages show elapsed time, surveyed terrain and speed.
- Ocean scouts detect repeated loops and look for a safe way to resume the selected edge. Saved scout trails keep their starting points. Land and ocean scouting can log out after an automatic stop if the option is enabled. Pressing Stop, Escape or taking over manually leaves your character logged in.
- Queue several saved fields for harvesting or full harvest-and-sow cycles. Paused jobs can be resumed after relogging. The field card shows queued and paused work and highlights the field, seed storage and unloading areas.
- The field action opens the card for the field you are standing on. From outside a field it opens the full list, where paused jobs and the queue remain accessible.
- After sowing, matching seeds can be transferred in bulk to a barrel in the seed storage area when crop and quality match to two decimal places. A full cupboard or blocked route can pause the task so you can continue it later.

### Interface and fixes

- **Flat terrain** reduces displayed elevation and retains low cliff ledges. Individual radius toggles support beehives, troughs, mound beds and mine supports. Choose rings or highlighted tiles. Placement previews show a circle.
- Native stacking, item quality, tracking, swimming and criminal acts are synchronized with the client controls. Auto-drink can use carried vessels without an equipped toolbelt.
- Timers, building numbers and saved data for cupboards, stockpiles and cave levels are separated by world.
- Production stations get a number after you use or explicitly save them. The quality journal adds an All tab, search, a location filter and a button to show each saved location on the map.
- Server spawn choices, including login at your Hearth Fire, are visible during loading. The pending **Burying the Dead** quest is selected at login unless you have already chosen another quest.
- Updated Russian translations for quest objectives, dungeon entrances, container contents, terrain and system messages. Hold Space to see the identified material or type of a stockpile. Exterior labels for barrels, demijohns and cisterns use the Russian content names.

## v1.3.0

### Map

- **Grouped markers:** Markers with the same name start collapsed in the full map and the separate map window. Click the group to see individual markers. Search still finds markers by name, number or quality.
- **Russian map labels:** Fixed English names on saved natural markers, from burrows and reefs to springs and mineral deposits. Manual marker names are unchanged.
- **Map display settings:** Removed duplicate herb icons while keeping visibility and sound settings. Wetland water and land now have distinct names, as do other different objects that shared a Russian label.
- **Credo gathering objectives:** Click the item icon next to a supported objective, such as gathering Waybroad, and choose **Show on map**. This highlights biomes where the item can be found.
- **Dungeon entrances:** Wolf and bat lairs and other supported entrances have map icon settings and stay marked after you leave. Ant dungeons are separate from ordinary anthills. Rock Crystal can be enabled before you discover it.
- **Icon visibility:** Individual checkboxes now hide saved markers as well. Natural resources and dungeon entrances are enabled by default without overriding existing choices. Marker names can be hidden automatically when zoomed out. Hover over an icon in map settings to see its English name.
- **Road markers:** Stone and wooden road signs and posts remain visible on the map once discovered. Each type has its own visibility checkbox, and names appear only on hover.
- Updated map icons for mine entrances, ladders up, gems, squirrel caches, and hearth fires. The mine level is still shown on the map and in the marker list, but no longer appears in a circle next to icons.
- **Map indoors:** General settings now lets you choose **Regular map**, **Room plan**, or **World map**. World map keeps the outdoor view and marks where you entered with a gold dot. On the regular map, updating the current room no longer erases previously saved tiles for neighboring houses and cellars.
- Round map buttons have no backing strip, with or without gold frames. Double-click a map resize corner to restore the size before the last resize rather than the size at login.
- **Village plans:** A new plan no longer inherits the name of another village you belong to. The village idol is labeled separately from the claim.

### Notifications

- The Lady’s Mantle indicator disappears silently when the gathering window ends. The start alert is unchanged.
- Battering rams and wrecking balls alert once per session. Entering and leaving a house or mine does not reset the alert: later sightings show only the arrow and map cross. To suppress repeat alerts after logging back in too, turn on **Do not repeat ram alerts after relogging** in General settings.
- Auto-drink now recognizes spring water in flasks and other supported containers.

### Farming

- **Field card:** Running field processing from a saved field opens its own compact card with crop readiness, recent harvest, and controls. The full list remains available with Shift or the All fields button.
- Interrupted field work can be resumed from the field card.
- Milk collection now reports total liters and volume-weighted average quality at the end of each pen. The character also looks for a path around obstacles before trying to lift the barrel.

### Production and timers

- Server wait times create timers for village idol readiness and personal claim expansion.
- Resource inspection shows real-world time alongside in-game refill time and uses the server's more precise estimate when available. The Timers window opens correctly after switching characters.
- An open gridiron takes priority over carried bags when transferring matching meat, including from stacks. Gridirons have numbered cooking timers and a completion notification.
- Added a **Salt all** button next to **Eat** on tables. It can use salt from your backpack or an open barrel nearby.
- The cheese chart now has a translucent background in the dark theme.

### Combat

- **Sword auto-combat:** The existing auto-combat toggle recognizes your sword even if you equip it mid-fight. With the required moves in the active deck, it builds initiative and attacks with the sword. If a move is missing, the client tells you once. It pauses only after three consecutive moves go unconfirmed, not after the first one.
- **Target selection before combat:** Ctrl+K marks the wild animal under the cursor, Ctrl+J and Ctrl+Shift+J cycle to the next and previous animal, and Ctrl+L attacks the marked target. Selecting a target does not start combat, and livestock are skipped. These shortcuts can be reassigned in **Keybindings → Additional**. You can also shoot the marked target or use a separate action to attack the nearest wild animal without marking it first.
- **Draw bow / Draw sword:** Two occupied hands are cleared safely, using one cell per item in the belt and then the backpack when needed. Switching back restores the sword and shield to their previous hands if they are still carried.
- Combat pursuit buttons fit within the panel, and Tab switches combat targets again.
- Added **Keep interface visible in combat** to Combat settings. Alt+Space can still toggle the compact interface manually.

### Interface

- The language selector is now at the top of Interface display settings.
- **Docked windows:** Resize the map, chat, and quest tracker as a single stack by dragging the bottom corner of the lowest window. Docked chat and quest windows no longer have separate title bars, and their close buttons move into the content row. Both windows use a translucent background in the dark theme.
- Interface display settings can hide the gold frames around the portrait, speed controls, minimap, chat, and quest tracker. The frame around the heart stays visible.
- The Equipment, Character Sheet, and separate Study windows now have translucent backgrounds in the dark theme.
- Sand now falls in the hourglass while an action is in progress.
- The “…” buttons next to the additional toolbars take you directly to their keyboard shortcuts.
- Hotkey and equipment toolbars now always use the compact style without a backing plate. The Clean toolbars checkbox has been removed.
- Crafting controls take up less space, and picking a recipe from crafting history keeps the window in place. Detailed action and inventory tooltips wait one second.
- Added an option to keep the study widget visible when every slot is occupied. The right pane of the character sheet now grows with the window.
- Fixed additional Russian credo objectives, quest icons, experience descriptions, item names, wounds, and server messages. Original objective names are available for looking them up. Trade invitations and additional variants of party and kinship invitations now have Russian translations.

---

## v1.2.1

### Map and quests

- **Find markers** by name, number or quality on the full map and in the separate map window. The clear button resets the search without removing markers. Deleting the selected marker is a separate action.
- **Natural resources** get persistent numbers and labels such as **Salt Basin 1 (q16)** on the map and in the marker list. Quality is recorded from inspection or fresh yields, including tar, ancient roots, fairy mushrooms and foul smoke.
- When inspection reports a refill time, the countdown appears in the **Natural resources** timer tab. Inspecting a meteorite can also start a cooldown timer.
- **Quest gathering hints** highlight suitable terrain. Starting a search collapses the hint into a chip on the map. Click the name to reopen it or the cross to stop searching. Completing the objective clears the highlight and temporary icon settings without changing normal filters.
- Completing one objective no longer collapses the remaining objectives into a progress counter.
- The full map fits inside the game window. The marker list is wider, with full names on hover. The separate map window supports keyboard input and scrolls in the same direction as the main map.
- Map display settings open above the map and use the available height. **Herbs** and other **Forageables** are separate. Added the anthill icon, removed the duplicate snapdragon entry, and suppressed duplicate labels for overlapping markers.

### Scripts and inventory

- **Water, clay, sand and soil quality sampling** in Xtensions takes one sample per click. Water uses an empty waterskin; the other scripts sample the tile under you.
- **Shore Scout** follows the shore by boat, samples water and clay, and can collect mussels. Its route and measurements stay on the map.
- **Hand equipment** in Xtensions uses game icons for available items. Double-click an item in the inventory or belt to swap it into your hands. Removed gear goes back into the belt when possible.
- Added **backpack auto-drop** controls: left-click to toggle; right-click to open the rules and item-type manager.
- In Shift-only preview mode, you can release Shift once the pointer is inside a belt, bag or stack preview.
- Each button on the two additional toolbars can have its own hotkey. General settings and map display settings have a search clear button.

### Other changes

- Furnaces display their saved Quality Journal value, even after logging back in. The numeric countdown has a small static clock icon.
- New village claim plans are no longer named after an unrelated village. The quality journal preserves separate building records.
- Right-clicking wooden, brick or stone fences or palisades no longer starts local pathfinding.
- Fixed meteorite ore pile icons and prevented hidden trees from flashing into view while terrain loads.
- Added Russian translations for quest objectives, natural resources, meteoric iron items and the combat pursuit button.

---

## v1.2.0 - Steam

- **Windows:** fixed a blank or stuck window when restarting the Steam client in fullscreen mode.

---

## v1.1.1

### Language

- The client now starts in English. The language you chose before is kept.
- To switch to Russian: on the login screen press the language button in the bottom-left corner. In the game press Ctrl+O to open the settings, type "language" in the search field, click the Language field (it is the first setting) and choose Russian. In the game the language applies after you close the client window completely and start it again.
- Русский: на экране входа нажмите кнопку языка в левом нижнем углу. В игре нажмите Ctrl+O, введите в поиске «язык» или "language", нажмите на поле «Язык» (оно первое в настройках) и выберите «Russian». В игре язык меняется после полного закрытия клиента и нового запуска.

### Interface

- A map icon for the moon moth was added to the list of icons.

---

## v1.1.0

Fixes and small improvements since v1.0.1.

### Fixes

- Left and right mouse clicks interrupt an action in progress (digging, chopping, crafting) again, not only Esc.
- A click on a fence or a fence corner is no longer swallowed by pathfinding, so fences can be built again.
- A menu choice such as "Dig clay" is no longer dropped when no route to the object is found: it goes to the server like in the plain game.
- Shearing script: the shears are placed into the hand slot instead of staying on the cursor.
- The wear label above the boat you are sitting in shows the same value as the boat bar.

### Interface

- Button panels no longer lie on top of one another: a panel dropped on another slides off it, and panels saved on top of each other are pulled apart.
- The ortho and free ortho cameras zoom out as far as the simple camera.
- New players start with the Xtensions menu opening sideways and with no terrain search switched on.
- More Russian translations, including the "route from the previous milestone is blocked" message.

---

## v1.0.1

The first public release of **Hearthborn Client**, a modified Haven & Hearth vanilla client inspired by Amber, Ender, and Hurricane.

Hearthborn focuses on improving the user interface, automating repetitive tasks, and making everyday gameplay more convenient while preserving the original game experience.

The client is approximately **98% translated into Russian**.

### User Interface & Inventory

- Redesigned user interface with customizable panels and settings.
- Improved item transfers, inventory management, and sorting.
- Cupboard sorting and automatic content icons displayed above cupboards.
- Additional information about items and objects.
- Quality highlighting with customizable colors and quality thresholds.
- Tree stumps remain visible when trees are hidden.

### Village & Personal Claim Planner

- Automatically generates plans of villages and personal claims.
- Displays buildings, fields, trees, smelters, and other structures.
- Supports custom areas, labels, and building names.
- Named buildings can display their labels directly in the game.
- Shows recorded quality information for supported objects.
- Plans can be exported and imported into another client.

### Quality Journal

- Records and organizes item quality information.
- Automatically remembers seed quality when planting crops.
- Compares planting quality with previously recorded values.
- Notifies you when better-quality seeds are available.
- Helps track quality improvements across production and farming.

### Automatic Timers

Timers are created automatically when supported production processes begin.

- Ore smelting.
- Clay firing and brick production.
- Baking.
- Silk production.
- Steel production.
- Other supported production processes.

The client notifies you when production is complete. Steel production also includes advance reminders to add fuel.

### Cheese Making Assistant

- Cheese production reference table.
- Displays expected cheese results on cheese racks.
- Shows possible next stages and where cheese should be moved.
- Helps plan cheese production without repeatedly checking external references.

### Farming & Animal Care

- Automated field harvesting and replanting.
- Sheep and goat shearing.
- Milk collection into a cistern.
- Milk quality reporting.

### Production & Processing Automation

- Place raw hides onto drying frames and collect dried hides.
- Move hides into tanning tubs and collect them when ready.
- Place cheese into cheese trays.
- Animal carcass processing.
- Automatic removal of unwanted items from inventory.
- Fish processing and inventory cleanup.

### Mining & Resource Management

- Mining assistant with a customized approach to mining safety.
- Rock stockpiles are colored according to their contents.
- Clay and brick stockpiles have distinct colors.
- Ore stockpiles display ore icons.
- Other stockpiles, including flowers, intestines, and entrails, display content icons.
- Hold **Space** to display rock names on stockpiles.
- Meteorite tracking assistant.

### Map in a Separate Window

- Open the live map in its own window and move it to a **second monitor**.
- The separate map stays fully interactive, shares its markers with the map inside the game, and remembers its size and place.

### Pathfinding & Movement

- Improved pathfinding for walking and horseback riding.
- Both pathfinding modes can be disabled in settings.
- Designed to make everyday navigation and travel easier.

### Combat Assistance

**Automatic Combat - Stage 1**

- Basic automatic attacks against animals.
- Particularly useful for beginners fighting ants, bats, and other creatures.
- Currently performs attacks only, without combat maneuvers.
- Further development is planned.

**Archery Assistant**

- Adds a shooting button during ranged combat.
- Automatically shoots at the last selected target.

### Privacy

The client doesn’t send any data anywhere except the default communication with the Haven & Hearth servers.

### And More

This release includes numerous smaller improvements, helpers, and quality-of-life features that are not individually listed here.

Explore the settings and discover what else is available.

---

**Special thanks** to the developers of the vanilla client, Amber, Ender, and Hurricane, whose work and ideas helped inspire Hearthborn.

Thank you to everyone supporting the project!
