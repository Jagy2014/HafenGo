# Storage and production visibility

Open **Container overview** from the container header. It starts collapsed each time you open a container.

## Cupboard contents at a glance

Open a cupboard or metal cabinet to record its contents. The most numerous item appears above the container. **Choose icon** sets an item manually, and **Automatic icon** restores the automatic choice. Settings control the size, color, and visibility.

![Cupboard contents shown above cupboards](../images/cupboard-info.jpg)

![Cupboard contents as item icons in the room](../images/cupboard%20icons.png)

![Cupboard window with an item tooltip](../images/cupboard.png)

## Barrel contents labels

- **Barrels.** Open once during the session to display the contents. Empty barrels are orange.
- **Stockpiles.** Deposit or withdraw an item to identify the contents. Hold **Space** to see names of identified stone piles. Use **Stockpile materials and contents** to control icons and colors. An icon on a mixed pile represents one observed item.

![Barrel contents labels and empty barrel highlighting](../images/barrels.png)

## Ready-to-collect tanning equipment

**Drying racks for hides** and **tanning tubs** are **highlighted in green when their contents are ready to collect**. This makes it easier to spot completed processing without checking each rack or tub individually.
**Curding tubs** also turn green when curd is ready. Empty tubs and tubs with
milk still processing keep their normal appearance; readiness comes from the
server's visible curd state, without opening the tub.
Use **Options → Plants and production → Highlight finished objects**.
Readiness takes priority over the red damage tint; cracks and remaining-health
numbers stay visible. Turning readiness off restores the usual damage tint.
The same panel controls **production progress on items**, automatic countdown
labels above objects, and automatic process-timer creation. Percentages use
server data from production windows; the switch does not hide study or buff meters.
Container colours remain available through the button in that panel.

## Item transfers and stockpile controls

See the [item transfer table](controls.md#transfers) for gestures by container, stockpile, or production station.

![Stockpile contents seen from a distance](../images/stockpiles.png)

![Stockpiles by material](../images/stockpiles%202.png)

### Transferring items from stacks

With a study desk or herbalist table open, **Shift+left-click** a stack to transfer the items inside.

### Why exact-name stockpile deposits matter

With an item on the cursor, **Shift+right-click** a pile to deposit the held subtype. Add **Ctrl** to deposit all accepted subtypes. Hide piles swap those gestures. For a new pile, hold the same modifiers when confirming with left-click.

### Matching items: inventory and bags

**Shift+Alt+left-click** moves matching items from the inventory or bag you clicked in, highest quality first. Use **right-click** for lowest first. **Shift+Ctrl+left-click** requests the game’s standard bulk transfer.

### Stockpile Take control

At the bottom of the stockpile window, enter an amount and press **Take**. An **empty field or 0** takes everything; a **positive number** takes exactly that many items, if available.

The mouse wheel over a stockpile still deposits or takes **one item at a time**. Hold **Shift** while scrolling to move items in batches.

### Inventory buttons and container overview

- **Stack** and **Unstack** combine and separate items. Left-click **Sort** for highest quality first or right-click for lowest. Large items stay in place.
- **Container overview** groups matching items and shows quantities and average quality. Use the search field, column headers, and group arrows to find items.
- Click a row to highlight its items, double-click to move the group to your backpack, or right-click for specific quantities and discard options. The **?** tooltip lists shortcuts.
- **Drop below quality** applies a strict threshold and keeps stacks with unknown quality. **Drop all…** matches the full name and resource. **Options → Containers → Container overview controls** changes quick quantities and discard confirmation. [Overview shortcuts](controls.md#transfers)

![Container overview](../images/container%20overview.png)

### Dropping items

- **Left-click the backpack’s drop button** to toggle dropping selected item types regardless of quality.
- **Right-click the button** to open the manager. Select item types under **Drop while the inventory button is on**. The manager also has quality thresholds for [mined materials](mining-safety.md).
- For a **one-time discard**, use the row menu or bin in the container overview.

**Keep the cursor empty** before sorting, stacking or unstacking, or using the matching-item transfer shortcut.

### Other production interactions

**Tar kiln:** With an empty cursor, **Shift + right-click** the kiln to collect the finished coal into your backpack in one batch, as space allows. **Right-click → Collect coal** also collects the finished coal, but one piece at a time. Neither action collects tar.

**Grain barrel:** To fill an empty barrel, pick up one grain stack and **Shift + right-click the barrel itself**. HafenGo deposits the held stack first, then transfers matching stacks from the main inventory as the barrel accepts them. A plain **right-click with a stack on the cursor** deposits only that stack. The open-window **Shift + Ctrl + left-click** shortcut is a separate transfer and may not work on an empty barrel.

[Back to features](../index.md#features)

### Automatic item stacking

**Options → General → Automatic item stacking** controls the game’s own stacking toggle at login and when changed. **Stack** in the inventory header combines items once.

### Barter stands

Open **Barter stands** in container search. Opening a trading stand records its offers. A blank search lists offers from all stands visited in the current world. Search by item name or item note. Each row shows the price per purchase, any minimum payment quality, and the last observed stock. Click an offer to locate the stand on the map. Opening the stand again refreshes its offers.
