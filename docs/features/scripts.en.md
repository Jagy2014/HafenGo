# Automation scripts and everyday helpers

See [Local client data](local-data.md) for the records that scripts save between sessions.

The **Xtensions** menu groups helpers for farming, livestock, mining, and production. Under **Interface display → Xtensions menu**, choose the **4×4** grid or expand it **Upward (4×12)** or **Sideways (12×4)**. Expanded menus show actions directly. **Back**, **Escape**, or clicking outside returns to the 4×4 grid.

![Xtensions action menu](../images/xtensions%20menu.png)

## Before you start

- Make sure the required items, tools, and nearby objects are available as described for each command.
- **Escape** stops the script from taking **further steps**. It does not undo actions already completed or reverse changes sent to the game.
- A command cannot create missing resources or bypass game requirements. Its scope is limited to the actions described below.

## Fuel and firing

### Add five logs

Adds **five logs** to a supported nearby target. Have the required logs available before starting. This is a fuel-loading action, not an ignition command; it does not light the fire.

### Add four branches to an oven

Places **four branches** into the **nearest oven**. Branches are taken **only from the main inventory**; the command does not search other containers or storage.

It **does not light** the oven. Press **Escape** to stop any remaining steps; branches already added stay added.

### Add nine coal to a smelter

Loads **nine pieces of coal** into a smelter, using coal from the **main inventory**. This command targets smelters, **not smokehouses**.

It **does not ignite** the smelter or obtain coal from other storage. **Escape** stops further steps, not fuel already inserted.

### Add twelve coal to a smelter

Loads **twelve pieces of coal** into a smelter, using coal from the **main inventory**. Smokehouses are **not** included.

Like the nine-coal command, it **does not ignite** the smelter. **Escape** only cancels subsequent actions.

**Fuel commands do not start fires.** Use the separate torch-lighting command when appropriate.

## Production stations

### Collect finished items from drying frames

Collects finished contents from drying frames in the **already loaded surrounding area**.

**Shift + the same action** instead hangs **raw hides** on drying frames. It does not search unloaded areas or guarantee that every frame is ready or usable. **Escape** stops the remaining operations without returning collected items or removing hides already hung.

### Collect finished leather

Collects finished leather from tanning tubs.

**Shift + the same action** instead loads **dried hides** into the tubs. It does not dry hides or complete tanning instantly. **Escape** prevents further steps but does not undo completed transfers.

### Fill cheese trays

Fills **open, empty cheese trays** using curd. The command requires **at least four pieces of the same curd**.

If **a different kind of curd appears on the cursor**, the script stops. It does not mix curd types, open closed trays automatically, or create missing curd. **Escape** stops further filling without undoing trays already filled.

### Light with a torch

Takes a **lit torch from the character's hand**, uses it to light the nearest supported target, then returns the torch to its original place.

Supported targets include a nearby **oven, smelter, crucible, kiln, or cauldron**. The command does not create or ignite an unlit torch, add fuel, or start unrelated production steps. **Escape** cancels further steps but cannot undo a fire already lit.

### Butcher fish

Processes fish in the inventory until no fish remain to process.

It does not obtain additional fish from the world or storage. **Escape** stops subsequent processing; fish already processed stay processed.

## Animals and trellis crops

### Saved crop fields { #saved-fields }

See [Crop fields](fields.md) for field setup, harvest, sowing, and the queue.

### Harvest trellis area

Choose the command, then use the gold crosshair to drag a rectangle around the
trellis row. The helper visits every ripe trellis plant inside, including several
trellises in the same tile. It skips young plants and bare trellises, and waits
for each plant to change after harvesting before continuing. Keep your scythe
equipped. The command does not replant or process the harvest. A full inventory
or an unreachable plant stops the run; select the area again to continue.

**Escape** stops further actions but does not undo a completed harvest.

### Destroy plants in trellis area

Choose the command, then draw a rectangle with the crosshair. It destroys all
trellis plants inside, including young plants, while leaving bare trellises and
other crops alone. Each plant is targeted by its own object ID, so three
trellises in one tile are all included. It waits for each removal before moving
on. The previous action IDs and toolbar assignments remain valid.

**Escape** or repeating the command cancels selection/work. Manual movement
stops an executing operation. Destroyed plants cannot be restored. If automatic drinking is configured, the
helper drinks between plant operations.

### Shoo the nearest animal

Shoos the nearest **stationary** supported animal: **horse, sheep, cow, pig, or goat**.

It does not target moving animals or other species. **Escape** stops any remaining actions; an animal already shooed will not be recalled.

### Clover

Feeds clover to a **stationary, tameable animal**. The command does not tame arbitrary animals automatically or pursue a moving target.

**Escape** stops further actions but does not reverse feeding already performed.

### Rope

Takes a rope from the **inventory** and leaves it **on the cursor** for the player to use.

It does not automatically attach the rope to an animal or return it to inventory. **Escape** stops further script steps; it does not necessarily clear the item already on the cursor.

### Call and mount a horse

Calls and mounts a horse. If the horse is **far away**, the command **whistles first**.

The command **does not start** if the character is already mounted or is in a boat. It does not guarantee that an unavailable horse will arrive. **Escape** stops any remaining steps, not a whistle or mounting action already performed.

### Dismount a rider

Uses the **nearest stationary horse** for the dismount-rider action.

It does not seek out moving horses or distant targets. **Escape** cancels subsequent steps but cannot reverse a completed action.

### Measure water quality

Individual sampling commands are under **Xtensions → Mining**.

Takes an **empty waterskin**, fills it from the nearest water within four tiles, reads the water quality, shows it in the chat, returns the waterskin to its inventory or bag and empties only that sample. **One press is one sample.** Press the button again from the next spot.

A waterskin that already holds something is treated as your drinking water and is never poured out: keep an empty one for sampling.

It is meant for a boat, but works anywhere with water in reach. **Escape**, another click on the map or any inventory action stops it; the waterskin on the cursor is put back.

### Measure clay, sand and soil quality

Dig the tile under you with the **Dig** action, read the quality of what came out, show it in the chat, and throw the digging away on the ground (into the water from a boat). **One press is one dig.** Use the clay button from a boat in shallow water, the sand button on a beach and the soil button on open ground; the three are separate, so you can look for only one of them.

One tile gives material of one quality, so the first piece is read.

A shovel must be equipped. Clay, sand or soil you already carry is not touched, but the script refuses to start while the inventory holds any of that material, so drop it first. If the dig gives nothing, you are told so and nothing is thrown away. One press is one dig: if the progress bar starts over (the digging repeats), the script breaks it off. **Escape**, another click on the map or any inventory action stops it, also in the middle of a dig, and the dig cursor is released so that your next click sails again.

### Scout { #shore-scout }

See the [Scout guide](scout.md) for boat and land modes, sampling, and stop settings.

### Equip in hands

![Equipment switching commands in the action menu](../images/equip.png)

Opens a window with one button for each kind of hand equipment that lies in your inventory: **Equip Bow**, **Equip Boar Spear**, **Equip Sword & Shield** and **Equip Travel Sacks**. A button puts that kind into your hands, and what was in your hands goes back to the inventory. The list follows the inventory while the window is open. The cursor must be empty. The same four actions can still be bound to keys in the key settings.

## Additional everyday helpers

### Collect milk and report quality

Collects milk and reports the quality of the milk obtained. The reported value reflects the collection performed by the helper; it is not a prediction of future milk quality.

![Milk collection areas](../images/milk%20collection.png)

Enter the pen before starting. Inside a saved pen, collection starts there; outside all saved pens, the helper asks you to select a new one. The new pen is added alongside the others, so cows, sheep and goats can each keep their own area. Saved pens survive login and are scoped to account, character and world. The earlier single saved pen is retained automatically. Animals are found again inside the selected boundaries on every run.

Area selection shows a gold crosshair and rectangle cursor, with instructions on hover. Hold the left mouse button and drag around the pen, including your character. **Escape** cancels selection. Empty or mixed-species pens do not replace your saved areas during a collection launch.

**Shift-click the milk command** to open **Pens**. Pens for cattle, sheep and goats appear first. Other pens follow, and pens of a known non-dairy species have no milk button. Each row shows the pen's name and size with controls for editing its name, changing its boundaries and deleting it. A pin marks the pen containing your character. The pencil turns the name into an input. Use the ✓ icon or Enter to save it. Existing names and boundaries carry over.

Clicking a row also highlights that area on the ground with a gold outline and
translucent fill. The area must be loaded. Closing the window removes its preview.

The **+** button saves another rectangle; **Change boundaries** edits the selected area when your character is inside it and keeps its name. **Cancel area selection**, Escape or closing settings releases map selection. **Collect milk here** uses your character's position, independently of the selected row.

Each run uses the nearest barrel and snapshots cisterns within 40 tiles of the
starting position. Before lifting the barrel or milking, it checks cistern
contents in that distance order, choosing the nearest empty cistern or one with
the same species' milk. Water, tanning fluid and other milk types are skipped.
Unreadable contents stop the check instead of being treated as empty. The
chosen destination stays fixed for that run; it is not saved between launches.
This check also runs when the animals have no milk. A full cistern or a failed
pour still stops collection with the milk retained in the barrel.
Currently launch each area separately; automatic touring of all areas is planned.

### Collect dreams

Collects dreams from nearby dreamcatchers. It operates on dreamcatchers accessible to the client in the surrounding area, not on objects elsewhere in the world.

### Butcher animals

Right-clicking a bag without modifiers opens it without stopping butchering. A successful run ends with the standard notification sound; cancellation and errors do not play the completion sound.

Starting the command immediately shows a message and writes it to **System**, followed by the number of carcasses found. Combat, an unavailable map, an occupied cursor or no nearby carcasses produces an explicit explanation. An unreadable nearby object does not block readable carcasses. If nothing is readable yet, the loading notice appears once and the check stops with an explanation after three seconds. Repeating this command cancels it; launching it while a different helper is active stops that helper and starts butchering.

Visits the animal carcasses currently visible within 20 tiles of your starting position. It finds a path to free ground beside each body, tries another approach if blocked, and skips an unreachable body with a message in System. It finishes one body before moving to the next: **Skin → Clean → Butcher → Collect Bones**.

The helper uses fresh context menus and waits for the current operation's progress bars, player pose and inventory receipts. There are no fixed repeat counts; partly processed carcasses continue with their available actions. Bones are selected from the fresh menu and acknowledged by the received items, even without a progress bar. Living animals without these actions are skipped.

Keep your tools equipped and leave inventory space for the products. Configured automatic drinking runs between operations. **Escape**, repeating the command, or manual movement/inventory actions stops the helper. Completion and skipped-body messages also appear in **System**.
