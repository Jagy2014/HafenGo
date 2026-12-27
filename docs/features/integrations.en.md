# Integrations

Open **Options → Integrations** to choose a map service and a destination for food observations in the current world. Automatic map uploads and food contributions have separate switches. Your upload link contains a personal key.

## Map

1. Select the service. **Site** opens its page when available. Get your personal upload link from the service and click **Paste link**.
2. Click **Check link** to verify the address.
3. Enable the channels you want and click **Save**. You can inspect another service's settings and return to your original service before saving.

### HafenGo public map

Click **Get key** to fill in the upload link for the current world, or paste a link you already have. **Upload terrain while exploring** sends terrain along with observed natural resources, Thingwalls, provinces, quest givers, and personal and village claim boundaries.

**Upload explored map** sends saved terrain and available layers to the HafenGo address in the link field. This button also works with automatic uploads switched off.

<!-- Screenshot: integrations-hafengo - HafenGo map settings with a blank or example upload link. -->

### HafenGo private map

Select **HafenGo private map** and use **Site** to open your account and get an upload link. Paste the link, enable **Upload terrain to the private map** and click **Save**. If public uploads are also enabled for this world, terrain goes to both maps. Use **Upload to private map** to send previously explored tiles.

### Dafels, Kami, and custom mappers

- **Dafels** uses the **Mapper** URL. Depending on the key's permissions, you can share terrain, character position, and markers. Provinces, personal claims, and village claims have separate switches.
- **Kami** and compatible **MapV4** services offer separate switches for terrain, position, and markers. You can filter manual markers by color. Position sharing includes your character's name.
- For a **Custom mapper**, use the personal address supplied by its administrator. The link format determines which switches appear, and the server and key permissions determine which data it accepts.

<!-- Screenshot: integrations-dafels - switches for claim boundaries and provinces. -->

See the [map guide](mapping.md) for supported protocols, one-time uploads, and map files.

## Food uploads { #food-uploads }

Enable **Update cookbook** to contribute to the public HafenGo catalogue. To send a copy, enable **Also send recipes to** and select a destination.

- **Private village.hafengo.com** prefills the cookbook key from your private map settings. If the field is empty, paste a village key or a full upload link. You can also enter a separate key for the cookbook.
- **Private hnhmap.xyz** uses a separate **Cookbook** or **Mapper** link with **Upload** permission.

Click **Save**. Connecting a village sends saved observations for the current world, then sends new observations as you play. Public and Dafels uploads send new observations on the next login.

In **Settings → Integrations → Village plan**, enable **Send village plan**, enter the village upload key and choose a saved village plan by name. While the character is in the game, the client checks for changes every minute and shares the selected plan with qualities from visible layers. The journal can stay closed and terrain uploads can stay off. Clear the checkbox and click **Save** to stop updates.

## Local map

Select **Open local map** in the map section. The browser shows the saved segments and markers for the current world. Choose a segment on the left. Search at the top finds markers across all segments. The round buttons on the left center on the Ring of Brodgar and toggle the grid, natural resources, Thingwalls, quest givers, personal and village claims, provinces and marker names. A gold dot marks an enabled layer. The map initially centers on your character when their position is known. Hover over a point to see its name. **Find me** switches to your character’s segment and centers the red position marker. Drag to pan and use the mouse wheel or the zoom buttons to change scale. Reload the page to see newly explored terrain and markers. The viewer is available on this computer while the character is logged in.
