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

Select **HafenGo private map** and use **Site** to open your account and get an upload link. Paste the link into the client and click **Upload to private map**. Private map uploads are manual. **Save** remembers your selection and turns off automatic map uploads for the current world.

### Dafels, Kami, and custom mappers

- **Dafels** uses the **Mapper** URL. Depending on the key's permissions, you can share terrain, character position, and markers. Provinces, personal claims, and village claims have separate switches.
- **Kami** and compatible **MapV4** services offer separate switches for terrain, position, and markers. You can filter manual markers by color. Position sharing includes your character's name.
- For a **Custom mapper**, use the personal address supplied by its administrator. The link format determines which switches appear, and the server and key permissions determine which data it accepts.

<!-- Screenshot: integrations-dafels - switches for claim boundaries and provinces. -->

See the [map guide](mapping.md) for supported protocols, one-time uploads, and map files.

## Food uploads { #food-uploads }

| Destination | Setup |
| --- | --- |
| **HafenGo** | Choose a HafenGo map and leave **Use a different cookbook** off. Food uploads use the public map key. Player observations are stored by world. |
| **Dafels on the same server** | Leave **Use a different cookbook** off. The client uses the **Mapper** link from the map settings. The key needs **Upload** permission. |
| **Dafels separate from the map** | Enable **Use a different cookbook**, select **Dafels**, and paste the **Cookbook** or **Mapper** URL with **Upload** permission. |
| **Kitten Rider** | Enable **Use a different cookbook** and select **LostJustice (Kitten Rider)**. The client obtains a key automatically. Kitten Rider can already be the default when you select Kami or a standard MapV4 service. |

Check the destination, enable **Send food data to Cookbook**, and click **Save**. The client contributes to one cookbook at a time. Hover over a food item until its full tooltip shows quality and food stats to submit an observation.

<!-- Screenshot: integrations-cookbook - separate Dafels cookbook settings with a blank or example link. -->

Open the [Cookbook](cookbook.md) to browse recipes, plan meals, or import a catalogue. The recipe source in that window is independent of the upload destination.
