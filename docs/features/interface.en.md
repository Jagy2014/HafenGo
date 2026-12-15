# Redesigned HafenGo interface

HafenGo provides a fully configurable in-game interface. You can keep the familiar Haven & Hearth action grid, use an expandable sidebar, and arrange the surrounding panels to suit your screen and play style.

See [keyboard shortcuts and item transfers](controls.md) for all built-in key assignments and the controls for inventories, stockpiles and production objects.

## Guides and tools

### Map and cookbook integrations

Open **Options → Integrations** to configure uploads. The [integration guide](integrations.md) explains the services, upload links, and sharing switches.

### In-game cookbook reference

The [Cookbook guide](cookbook.md) covers the four tabs, recipe sources, and the in-game food forecast.

### Game Journal

[Open the Game Journal guide](game-journal.md).

### Sign-in and character selection

The sign-out button is below character creation. After **Play**, **Loading…** stays visible until the map appears.

### Attribute and ability tooltips

Hover over an attribute or ability in the Character Sheet to see its bonuses and description. [Attributes](https://ringofbrodgar.com/wiki/Attributes) · [Abilities](https://ringofbrodgar.com/wiki/Abilities)

### Roast fish and meat previews

Hover over raw fish or meat to preview the FEP and hunger of a plain roast.

<details markdown="1">
<summary>Formula, bonuses, and sources</summary>

Raw fish, filets and meat show a preview of an ordinary unseasoned roast. The character's world is selected using the ID supplied by the server. For worlds 16 and 16.2, hunger per piece in promille is `(sum of +1 FEP + 2 × sum of +2 FEP) / food ratio × (quality / 10)^(1/4)`. FEPs still scale with the square root of quality, so better quality improves FEP per hunger. For example, roast eel uses 0.64‰ at Q10 and 1.28‰ at Q160.

The preview uses raw ingredient quality; actual roast quality is capped by Perception and Survival. The fresh roast bonus increases both FEP and hunger by 25%. Table bonuses are excluded. Cooked food keeps the server's own information. An unverified world or food ratio shows a dash and an explanation instead of a hunger estimate.

The formula follows the [World 16 announcement](https://www.havenandhearth.com/forum/viewtopic.php?f=39&t=76519). [World 16.2](https://www.havenandhearth.com/forum/viewtopic.php?f=39&t=80996) changes to hunger recovery over time do not replace the food's hunger cost. Ratios and base-value corrections were checked on November 12, 2026 against [Kitten Rider Cookbook](https://cookbook.kittenrider.com/), with data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the client contains adapted values. Hovering does not use the network.

</details>

### Enhanced Inspect

**Inspect** shows a structure’s materials. Hold **Shift** to see its resource ID.

![Inspect showing the materials used to build a house](../images/inspect.png)

### Building designer { #building-designer }

[Preview materials and plan a construction](building-designer.md).

### Interface widgets

HafenGo provides compact **widgets** for frequently used windows and information. They keep essential controls accessible without leaving every full-sized window open.

![HafenGo interface widgets for map, study, chat, claim plan, quest journal, and clock](../images/widgets.png)

- **Map:** You can close the map completely. A **Map widget** remains available; click it to reopen the map.
- **Chat:** When the chat window is closed, a **Chat widget** appears. An indicator on the widget shows unread messages; click it to open the chat. You can optionally enable **automatic chat opening when a new message arrives** in the settings. **System messages do not count** as new chat messages and do not trigger automatic opening.
- **Study:** A **brain icon** appears when there are free slots in the study window. Click it to open the **compact study window**. Enable **Refill study from inventory** to fill spare space after the study desk has refilled. The client checks the item size, available attention, and experience points.
- **Claim Plan:** Click to open the **village or personal claim plan**.
- ![](../images/xtensions/quest-help.png){ .xtension-icon } **Quest Journal:** Click to open the quest journal. **Hover** over the widget to see the active quest and its objectives.
- **Clock:** **Hover** over the clock to see additional world and session information. You can also enable **FPS and server ping indicators** in the settings; they appear **to the right of the clock**.
- **Lady's Mantle:** at dawn (04:45–07:15 game time) a status icon with a countdown appears, together with a sound and a chat message when the time begins and ends. The notification can be switched off in the general settings.

![Lady's Mantle status icon with a countdown and the chat message that the time has begun](../images/dawy-ladys-time.jpg)

### Cupboard contents at a glance

Open a cupboard once to see an icon for its most common item. You can change the icon, its size, and its color. [Storage and stockpiles](storage.md)

![Item icons displayed above cupboards](../images/cupboard-info.jpg)

### Room plan

Indoors, the minimap shows the room layout and the contents of cupboards you have opened.

![Room plan showing previously observed cupboard contents](../images/room%20plan.png)

### Object radii

![](../images/xtensions/object-radii.png){ .xtension-icon } Toggle a group in **Xtensions → Object radii**.

- ![](../images/xtensions/radius-beehive.png){ .xtension-icon } Beehives
- ![](../images/xtensions/radius-trough.png){ .xtension-icon } Feeding troughs
- ![](../images/xtensions/radius-moundbed.png){ .xtension-icon } Mound beds
- ![](../images/xtensions/radius-minesupport.png){ .xtension-icon } Mine supports
- ![](../images/xtensions/radius-vflag.png){ .xtension-icon } Village banners

**Alt+left-click** an object to toggle its group. **Alt+right-click** toggles the individual object.

### Remaining structure health

Enable **Settings → General Settings → Show remaining building health (%)**. Damaged structures turn red and display their remaining health.

### Hide trees and bushes

[Hiding plants and tracking discoveries](plant-display.md).

## Menus and toolbars

### Choose your action menu

Under **Settings → Interface Display → Menu**, choose the **Grid** or **Sidebar**. Both contain the same actions and categories. New entries are highlighted in green.

#### Classic menu layouts

Put the 4×4 grid in either bottom corner. **Xtensions menu** opens as 4×4, upward (4×12), or sideways (12×4).

![Classic action grid in the bottom-left corner](../images/classic%20menu%20left.png)

![Classic action grid in the bottom-right corner](../images/classic%20menu%20right.png)

#### Sidebar menu

Place the sidebar on the left, right, or bottom edge. Scroll long lists with the mouse wheel.

![Sidebar menu on the left](../images/new-menu-left.png)

![Sidebar menu on the right](../images/new-menu-right.png)

![Sidebar menu as a row on the bottom edge](../images/new-menu-middle.png)

### Movable system menu

- **Grid.** Inventory, equipment, character, kin, and settings sit above the grid. Claim overlays are under **Government**.
- **Sidebar.** Under **Settings → Interface Display → System Menu**, choose a horizontal or vertical strip for inventory, claim overlays, and settings.
- **Portrait.** Left-click for equipment and right-click for the Character Sheet. The heart opens kin and friends. Action Search is at the end of the main action menu.

### Arrange your toolbars

F-key and numeric toolbars can be moved around the screen and arranged horizontally or vertically. Cells have no gaps between them. Two additional panels hold 10 and 12 cells, matching the size of the numeric and F-key panels respectively. Each can be moved, hidden and turned vertically independently in **Interface display**. Their size stays fixed as icons are added or the screen is resized. Icon assignments and panel positions are saved. Supported bars can also be attached to the bottom edge.

Drag a toolbar by its background or frame. When an icon occupies the area you need to drag, hold **Alt/Option** while dragging. Action toolbars snap to each other, making it easy to arrange them as a group.

### Keys for the additional toolbars

Every button of **Additional toolbar 1** (10 buttons) and **Additional toolbar 2** (12 buttons) can have a key of its own. Open **Options → Keybindings → Toolbars**, press the button next to the one you want and press the key or combination; **Escape** cancels, **Backspace** restores the default (no key) and **Delete** clears it. A key belongs to the place on the toolbar, button 1 to the last one, and uses whatever icon stands there, the same as a click. The key appears in the corner of its button. A key that another shortcut already uses is refused with a message naming that shortcut. Keys do nothing while their toolbar is hidden.

## Character and windows

### Position the portrait and status indicators

Move the character portrait and status bars together to the right side if you prefer a mirrored HUD. Surrounding indicators adjust to the new position. Show or hide supported indicators, including food and hunger meters, water and tea, study reminders, FPS/ping, and other utility widgets.

**Character portrait shortcuts:** **Left-click (LMB)** the portrait to open the **Equipment** window. **Right-click (RMB)** the portrait to open the **Character Sheet** window.

Right-click the health bar to open the **Health & Wounds** tab in the character sheet. The health bar tooltip shows this shortcut.

**Water and auto-drink:** Click the **water capacity indicator** to drink water manually. You can also enable **Auto-drink** in **Settings** and choose the fatigue threshold at which the character drinks automatically: **25%, 50%, or 75%**.

![Character portrait with status bars and indicators](../images/portreit.png)

### Adjust appearance and scale

Use **Options → Interface scale** to change panel scale (it resizes only the button panels: the 4×4 menu, the 0–9 and F panels, extra panels and the equipment strip; windows keep their size), portrait scale and font size next to the interface scale itself. **Options → Interface display** keeps the light interface option and the toolbars. These settings let you choose between a compact workspace and larger, more accessible controls.

![Interface display settings](../images/settings.png)

### Redesigned Character Sheet

The **Character Sheet** presents character progression and food-related information in a clearer layout. The **Base Attributes** table shows base values, positive and negative modifiers, and resulting totals side by side. **Food Satiations** lists food types and their current percentages, while **Food Event Points** and **Hunger Level** are displayed as prominent progress bars. The familiar character-sheet category icons remain accessible along the bottom.

![Redesigned Character Sheet showing attributes, food satiations, and progress bars](../images/Character%20Sheet.png)

![Health & Wounds tab of the Character Sheet](../images/health%20and%20wounds.png)

### Equipment window and bonuses

The **Equipment** window now includes an **Equipment bonuses** panel, showing the combined bonuses provided by equipped items. It displays bonuses to character attributes and skills, as well as learning ability, inventory space, armor deflection and absorption, **Concealment (Int × Ste)**, and **Detection (Prc × Exp)**. This makes it easier to review equipment effects without inspecting each item separately.

![Equipment window showing equipment bonuses](../images/character%20window.png)

### Quest journal, chat, and equipment

Action progress uses a compact authored hourglass, a gold progress ring and a
percentage below. The ring follows server progress; the background is transparent
and the text has only a thin outline. Action cancellation is unchanged.

The **Quest journal** is a movable window that keeps active quests and objectives visible. Chat can be repositioned and resized. The equipment strip can be arranged vertically or horizontally, with configurable visible slots. Chat, the quest journal, and the map snap to each other and to the edges of the screen. Action toolbars also snap together.

A bow in your hands, inventory or belt shows the total number of arrows you carry, including packets, nested bags and quivers. A quiver shows only the arrows it contains. The tooltips list the quantity and average quality of each arrow type. Averages are weighted by the number of arrows, including packets. A question mark means the count or quality is still unknown. When quality is shown at the bottom, the arrow count moves to the top-right.

![Arrows carried on the equipment strip, with the quantity and average quality in the tooltip](../images/arrows%20left.png)

On login and game-window resize, the chat window is fitted to the available screen area. A chat larger than the screen is reduced, while a closed chat stays closed. **Ctrl + C** opens the chat and brings its window into view.

Minimap, chat and quest-journal attachments to screen edges and to each other
survive login. They follow the chosen edge when resolution or scale changes;
temporary fitting preserves their attachments. Reopening the map through its
widget brings it into view. Dragging away or resizing detaches the affected window.

Stacked minimap, chat and quest-journal windows share a single gold separator
without a gap. Lower captions sit inside opaque header bands, so they do not
cover the window above. Clicking any window raises the whole stack while keeping
its top-to-bottom order. Screen-edge magnets keep the full title visible.

Resize **chat and the quest journal** using the visible stripes in the **outer bottom-left corner**: drag left to widen and down to make taller. The top and right edges stay fixed. **Double-click that corner** to restore the size and position from before the stretch. The chat grip also works without its frame.

Chat, the journal and the map have a matching gold grip in the **bottom-right corner**, above their contents. Drag right and down while keeping the top and left edges fixed. The entire 20×20 square accepts a drag, including the space between the stripes. Double-click the map's right corner to restore its previous size.

![Quest journal with active objectives](../images/quest-journal.png)

## Display

### Fonts

HafenGo includes Noto Sans. Change the text size under **Settings → Interface Scale → Font Size** (75–150%), then restart the client.

### Cave layers

Left-click **Cave layers** to toggle the overlay. The first activation opens level 1. Right-click to choose one of nine levels and adjust its opacity. The next activation uses the last selected level.

### Compact interface

Press **Alt+Space** to toggle compact UI. During combat, the client can automatically hide nonessential windows and toolbars to keep the action visible. The shortcut also works outside combat. The map displays the shortcut for restoring the panels. The compact map keeps marker icons visible and hides their names. Drag its top-right corner to resize it.

To turn off automatic hiding, enable **Keep interface visible in combat** under **Options → Combat settings**.

**Compact UI:**

![Compact interface with nonessential panels hidden](../images/compact%20ui.png)

**Compact UI in combat:**

![Compact interface during combat](../images/combat-ui.jpg)

### Example layouts

The status widgets beneath the portrait fit **16 icons per row** before wrapping.
Combat buff rows retain their usual eight-icon layout.

The screenshots above demonstrate different configurations, not fixed presets. You can mix their arrangements to build your own layout.
