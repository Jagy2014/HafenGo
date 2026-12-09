# Map integrations and exports

Open **Options → Integrations** after entering the world you want to configure. Under **Map**, select a service, paste its personal upload link using **Paste link**, and click **Check link**. Then choose what to share and click **Save**. The client uses one active map destination. Automatic map channels and [food contributions](cookbook.md) have separate switches.

## HafenGo

1. Select **HafenGo**. Click **Get key** to fill the upload link for the current world, or paste a personal HafenGo link you already have. Keep the full link private, including the key after `#`.
2. Turn on **Upload terrain while exploring** and select **Save**. Terrain uploads include natural resources, Thingwalls, provinces, quest givers, and observed personal and village claim boundaries. Claim uploads include only the boundaries.
3. Select **Upload explored map** under **One-time uploads** to send saved terrain and all saved layers. The button uses the link in the form and works with automatic uploads switched off. To change the saved link or automatic settings, select **Save**.

The public HafenGo server accepts dedicated map layers and points. It has no upload route for character positions or arbitrary map markers.

Anyone can browse the public map and download the available `.hmap` for the selected world. The download contains the server's available native map data. [HafenGo Map](https://map.hafengo.com/)

## Kami (Hearthworld)

1. Copy your personal upload endpoint from your Hearthworld mapper settings.
2. Select **Kami** and paste the endpoint. The public map viewer URL is for browsing.
3. Choose terrain, character position, or map markers. Position sharing sends your character name and location. Marker sharing includes eligible automatic markers and manual markers in the selected colors. Each channel has its own switch.

If **Check link** reports an expired certificate, the upload endpoint must renew its certificate before HafenGo can connect. [Hearthworld map](https://map.hearthworld.com/)

KamiClient also implements province overlay uploads, one-time uploads of saved maps, and uploads of resource inspection results. HafenGo currently lacks these operations and food uploads to Hearthworld itself. You can select Kitten Rider or Dafels as the food destination. [KamiClient source](https://github.com/DerKamii/KamiClient/blob/76964cb7ea33c198a29e401c55c0ca74849a74a2/src/integrations/mapv4/MappingClient.java)

## Dafels (HnH Mapper)

1. Open your map's admin settings in HnH Mapper and copy the **Mapper** URL for your token. Use **Mapper** for the map configuration. For food contributions, the same link can be reused if the token has **Upload** permission.
2. Select **Dafels**, paste the link, then check it. Select terrain, character position, or markers according to the token's permissions. Use the manual marker colors to choose which of your markers to share.
3. To transfer an existing map to Dafels, export a `.hmap` and import it in Dafels with **Merge**. The administrator's import limits apply. [HnH Mapper](https://hnhmap.xyz/)

Dafels has separate switches for personal claims, village claims, and provinces. They send layers observed while exploring. The token must have **Upload** permission, and the mapper must already know the grid. For saved maps, you can still import a `.hmap` on the website. The marker switch sends the markers, with manual marker colors used to filter outgoing markers. [Dafels upload handlers](https://github.com/dafels/HnHMapperServer/blob/e354d2512a358f2a90404e8e6f47600c275fd508/src/HnHMapperServer.Api/Endpoints/ClientEndpoints.cs)

## Other MapV4 servers

Choose **Custom mapper** and paste the personal HTTPS endpoint supplied by the administrator. The client offers terrain, positions, and markers for MapV4 links. The switches depend on the address format. **Check link** checks the protocol version. Channel support and permissions depend on the server and your link.

## Map files

Use **Options → Map files** or the map window's export menu to export or import a `.hmap`. A `.hmap` can carry terrain, saved layers, and markers, depending on the data in the source map. The map can also be exported as a PNG image or individual PNG tiles.
