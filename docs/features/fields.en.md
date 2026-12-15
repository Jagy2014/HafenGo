# Crop fields

![](../images/xtensions/wheat-fields.png){ .xtension-icon }

Open **Xtensions → Farming → Process field**. If your character is standing inside a configured field, the assistant starts processing it and opens its field card. **Shift+click** the command or click **All fields** to open the list without starting work.

![Fields list with the crop filter and queue button](../images/field-list.png)

## Set up a field

1. Click **+** in **Fields** and mark the crop area on the map. Use the pencil in the field card's title bar to change its number.
2. Pick the crop or use automatic detection. For an empty field, choose the crop you want to sow.
3. Mark a seed or planting-stock area and a separate crop stockpile area. Click **Done**.

Fields cover up to 256 tiles and are saved per account, character, and world.

![Field card with seed and harvest areas](../images/field-settings.png)

## Harvest and sow

With crop growth stages enabled, ripe plants show their stage above the crop. Hold **Space** to reveal stages for plants that are still growing.

![Field card showing recorded harvest quality](../images/field.png)

| Action | What it does |
| --- | --- |
| **Process** | Harvests ripe crops, sows empty tiles, and stores the crop and leftover seeds. |
| **Harvest only** | Harvests and stores the crop without sowing. |
| **Sow** | Sows empty tiles and leaves the plants already growing in place. |

Use **Harvest only** for withered crops (`Fallowplant`). A saved field boundary is enough. The assistant leaves the recovered seeds in your inventory.

The field card shows progress and displays quality beside **Last harvest** and **Last sowing** when it was measured. If the harvest had several qualities, the card shows their average. Click **Pause** to edit settings once the assistant has paused and the cursor is empty. Redrawing the field boundary resets progress and recorded sowing quality for the old area. Click **Continue** to resume saved work.

When seeds run short, the message names the crop you need. Add seeds to the seed area and click **Continue**. To sow a different crop, select it in the field card first.

<!-- Screenshot: fields-paused - paused field, Continue button, and the message naming the missing seed type. -->

## Field queue

Open **All fields → Field queue**. Click **Add** beside a field to move it to the queue below the main list. **Remove** returns it to the main list. Click **Process** or **Harvest only** below the queue to run that action on the fields in order.

Double-click a field in either list to walk there if its part of the map is loaded. When you enter a field, its row is highlighted and scrolled into view. **Stop queue** saves the current stage and the remaining order, **Resume queue** continues, and **Clear queue** empties the queue.

![Field queue and its start buttons](../images/field-queue.png)

## Supported crops

- **Grains and seed crops** - wheat, barley, millet, flax, hemp for seeds, pipeweed, and poppy.
- **Root crops and alliums** - carrot, turnip, beetroot, radish, red, yellow, and white onion, garlic, and leek.
- Lettuce, kale, watermelon, and pumpkin.

## Large crops

Leave a free rectangle in your inventory for large crops. A head of lettuce needs **2×1** slots, a watermelon **2×2**, and a pumpkin **3×3**. Watermelons and pumpkins are stored whole. Put their seeds in the seed area before starting a full harvest and sowing cycle.

## Seeds and planting stock

For standard sowing with seed packets, enable **Settings → Plants and production → Best seeds first**. **Shift+right-click** a packet of the crop in your main inventory and drag across the whole field once. The client skips occupied tiles and sows in batches from highest to lowest quality. Press **Esc** to stop.

The assistant sows with suitable stock from your inventory first, then from cupboards and chests in the seed area. If more seeds are needed, it takes whole packets of the chosen crop from barrels until there is enough for the remaining tiles or until your inventory fills up. In the latter case it sows in batches. For crops with seed packets, one barrel can serve as the entire seed store.

After harvesting in **Harvest only** or sowing in **Process**, the assistant stores compatible leftover seeds in barrels in the same area. It puts one packet into an empty barrel first. For a barrel with seeds, it adds packets of the same crop if the quality matches to two decimal places.

Plant leeks using mature leeks. Wheat takes five seeds per tile, or 320 seeds for an 8×8 field.

## If processing stops

- After you mark the boundary, the client waits up to 15 seconds for map and plant data. Once the boundary is saved, you can choose the crop manually.
- Keep the seed and harvest areas within 40 tiles of the field. If storage is full or the path is blocked, clear space or unblock the path and click **Continue**. The assistant checks the plants against its saved progress when it resumes.
- Enable **Ask about seed quality** to confirm sowing when your planting stock is below the Quality Journal record. This setting applies to all fields.
- Plant garlic from whole bulbs. For pipeweed, seeds are kept for sowing and fresh leaves go to the harvest stockpiles.
