# Automation scripts and everyday helpers

See [Local client data](local-data.md) for the records that scripts save between sessions.

![](../images/xtensions/xtensions.png){ .xtension-icon } The **Xtensions** menu groups helpers for farming, livestock, mining, and production. Under **Interface display → Xtensions menu**, choose the **4×4** grid or expand it **Upward (4×12)** or **Sideways (12×4)**. Expanded menus show actions directly. **Back**, **Escape**, or clicking outside returns to the 4×4 grid.

![Xtensions action menu](../images/xtensions%20menu.png)

## Before you start

Keep the tools and supplies for the task nearby. Press **Escape** to stop further actions.

## Fuel and firing

![](../images/xtensions/production.png){ .xtension-icon } **Xtensions → Furnaces and fuel**

Fuel commands load the target. Use **Light with a torch** to ignite it.

### Add five wood blocks to a smoke shed { #add-five-logs }

![](../images/xtensions/wood5.png){ .xtension-icon } Loads five wood blocks into the nearest smoke shed.

### Add four branches to an oven

![](../images/xtensions/branchoven.png){ .xtension-icon } Loads four branches from your main inventory into the nearest oven.

### Add nine coal to a smelter

![](../images/xtensions/coal9.png){ .xtension-icon } Loads nine coal from your main inventory into a smelter.

### Add twelve coal to a smelter

![](../images/xtensions/coal12.png){ .xtension-icon } Loads twelve coal from your main inventory into a smelter.

### Light with a torch

![](../images/xtensions/torch.png){ .xtension-icon } Hold a lit torch. The helper uses it on the nearest oven, smelter, crucible, kiln, or cauldron, then puts it back.

## Animals and products

![](../images/xtensions/animals.png){ .xtension-icon } **Xtensions → Animals and products**

### Collect finished items from drying frames

![](../images/xtensions/drycollect.png){ .xtension-icon } Collects finished items from nearby loaded drying frames. **Shift-click** to hang raw hides.

### Collect finished leather

![](../images/xtensions/leathercollect.png){ .xtension-icon } Collects finished leather from tanning tubs. **Shift-click** to load dried hides.

Drying frames and tanning tubs are recorded within 20 tiles of the starting position. Each visit uses the nearest eligible object from that list.

### Fill cheese trays

![](../images/xtensions/cheesetrayfiller.png){ .xtension-icon } Open empty trays and have at least four pieces of the same curd. Filling stops if a different curd reaches the cursor.

### Butcher fish

![](../images/xtensions/fish.png){ .xtension-icon } Processes the fish in your inventory.

### Butcher animals

- **Shift+right-click** a carcass to run all butchering steps on that carcass.
![](../images/xtensions/butcher.png){ .xtension-icon }

- Equip your tools and make room in your inventory. The helper visits reachable carcasses within 20 tiles of your starting position.
- It completes **Skin → Clean → Butcher → Collect Bones** on each body and reports blocked or skipped targets in **System**.
- **Escape**, a repeat of the command, or manual movement or inventory actions stops the run. You can open a bag with right-click. A successful run plays the completion sound.

## Animals and trellis crops

![](../images/xtensions/farming.png){ .xtension-icon } **Xtensions → Farming**

### Saved crop fields { #saved-fields }

![](../images/xtensions/wheat-fields.png){ .xtension-icon } See [Crop fields](fields.md) for field setup, harvest, sowing, and the queue.

### Harvest trellis area

![](../images/xtensions/trellisharvest.png){ .xtension-icon } Equip a scythe and drag a rectangle with the gold crosshair. The helper harvests ripe trellis plants, including several in one tile. If the inventory fills or a plant is unreachable, select the area again to resume.

### Destroy plants in trellis area

![](../images/xtensions/trellisdestroy.png){ .xtension-icon } Drag a rectangle to remove the plants growing on trellises, including young plants. Bare trellises and other crops remain. **Escape**, a repeat of the command, or manual movement stops the run. Configured auto-drinking runs between plants.

### Shoo the nearest animal

![](../images/xtensions/shoo.png){ .xtension-icon } Shoos the nearest stationary horse, sheep, cow, pig, or goat.

### Clover

![](../images/xtensions/clover.png){ .xtension-icon } Feeds clover to a stationary, tameable animal.

### Rope

![](../images/xtensions/rope.png){ .xtension-icon } Uses a rope on a nearby suitable standing animal and leaves it on the cursor.

### Call and mount a horse

![](../images/xtensions/mount-horse.png){ .xtension-icon } Calls and mounts your horse. If it is far away, the helper whistles first. Start on foot.

### Dismount a rider

![](../images/xtensions/dismount.png){ .xtension-icon } Targets the nearest stationary horse.

## Resource sampling

![](../images/xtensions/mining-building.png){ .xtension-icon } **Xtensions → Mining**

### Measure water quality

![](../images/xtensions/water.png){ .xtension-icon } Under **Xtensions → Mining**, take one sample per press. Bring an empty waterskin and stand within four tiles of water. The result appears in chat and the empty waterskin goes back. **Escape**, a map click, or inventory activity cancels the sample.

### Measure clay, sand and soil quality

Equip a shovel and clear the material you want to test from your inventory. Use ![](../images/xtensions/clay.png){ .xtension-icon } **Clay** from a boat in shallows, ![](../images/xtensions/sand.png){ .xtension-icon } **Sand** on a beach, or ![](../images/xtensions/soil.png){ .xtension-icon } **Soil** on open ground. Each press digs once, reports quality in chat, and drops the sample. **Escape**, a map click, or inventory activity cancels.

### Scout { #shore-scout }

![](../images/xtensions/scout.png){ .xtension-icon } See the [Scout guide](scout.md) for boat and land modes, sampling, and stop settings.

## Travel and equipment

- ![](../images/xtensions/coracle.png){ .xtension-icon } **Use or pick up coracle.** Boards a coracle in shallow water or picks it up by the shore.
- ![](../images/xtensions/skis.png){ .xtension-icon } **Use or pick up skis.** Leave 2×3 inventory space if the cape slot is occupied.
- ![](../images/xtensions/refill-drinks.png){ .xtension-icon } **Refill drinks.** Use a well or fresh surface water to top up a partially filled container.

### Equip in hands

![](../images/xtensions/hands.png){ .xtension-icon } The menu shows icons only for equipment currently in your inventory or on your belt. With an empty cursor, click an icon to equip the item. Previously held equipment returns to the inventory. You can bind the same actions to keys.

![Equipment switching commands in the action menu](../images/equip.png)

## Additional everyday helpers

- ![](../images/xtensions/roastspit.png){ .xtension-icon } **Roasting Spit Bot.** Bring raw food and stand within two tiles of a fire with a roasting spit.
- ![](../images/xtensions/cellar.png){ .xtension-icon } **Cellar Digging Bot.** Repeats digging at a loaded cellar entrance and chips boulders that block progress.
- ![](../images/xtensions/chipstone.png){ .xtension-icon } **Chip stone.** Chips nearby ordinary boulders.

### Collect milk and report quality

![](../images/xtensions/milk.png){ .xtension-icon } ![](../images/xtensions/shear.png){ .xtension-icon } [Milking and shearing](livestock-scripts.md).

### Collect dreams

![](../images/xtensions/dream.png){ .xtension-icon } Collects dreams from nearby loaded dreamcatchers.
