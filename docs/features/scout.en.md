# Scout

![](../images/xtensions/scout.png){ .xtension-icon } Open **Xtensions → Scout**. Choose a mode, review its settings, and click **Start**. Board a boat for water modes. Start outdoors for land modes.

## Scout by boat

| Mode | When to use it | How the boat travels |
| --- | --- | --- |
| **Collect samples by boat** | To measure water or clay quality or collect mussels. | Follows the shore and stops at the chosen interval. |
| **Scout along an edge by boat** | To follow a shoreline or a change in water depth. | **Along the shore** follows the bank. **Along the shallows** follows coastal shallows past river mouths when started at sea. When started in a river, it follows the channel. **Along the deep ocean** follows the coastal shallows from the deep ocean side, passing river mouths. **Along the high seas** follows the navigable side of the high seas boundary. Start near the chosen edge. The window remembers your selection. |
| **Explore uncharted areas by boat** | To uncover black areas of the map, including those away from shore. | Finds the nearest reachable edge of explored water on the saved map and replans as it reveals new tiles. It excludes the deepest ocean tiles. |

In both ocean edge modes, a boat that loses the edge searches for a deep-water route back to the selected boundary. If terrain is still loading or the search reaches its distance limit, the scout waits and retries. Losing the edge triggers automatic logout only after the search exhausts the reachable passages.

Scouts and travel-to-point routes allow 6 extra tiles outside the red danger circle. Boat routes allow 14 tiles for walruses and narwhals. If a walrus moves close, the boat looks for a way out that keeps its distance from the others.

Use **Edge on the right** to keep the shore or depth boundary on the right as you travel. Clear the checkbox to keep it on the left.

In **Along the shore** mode, the boat can move offshore to go around a wide reed bed in open water, then rejoin the shore farther along its course. If the boat returns to the same obstruction, the scout looks for a different place to rejoin the shore.


### Take samples

Select **Water**, **Clay**, **Mussels**, or a combination. Set the interval between stops from 2 to 80 game tiles. For water, carry an empty waterskin. For clay, equip a shovel, remove any clay already in your inventory, and start near shallow water.

When sampling water or clay, the scout picks mussels within six tiles of the stop. With only mussels selected, the boat can sail to clusters within twenty tiles.

![Sampling options and sample markers](../images/scout-1.png)

Results appear in System chat. **Show sample markers** controls visibility of saved samples on the minimap and world map. Right-click a sample marker or the travel-trail button to clear samples and trails. For commands that take individual samples, see the [automation guide](scripts.md).

## Scout on land

Open **Explore on foot** and choose a route. The window remembers your last selection.

| Mode | How it chooses the route |
| --- | --- |
| **Free exploration** | Chooses the next area based on the terrain around your character. The scout can turn and travel through familiar ground as it explores. |
| **Along the shore** | Follows the shoreline from land. Start near the shore and choose the side with **Edge on the right**. |
| **By compass** | Travels north, east, south, or west. The scout goes around obstacles and tries to return to the chosen course. |

The separate **Explore uncharted areas on foot** mode uses the saved map to reach the nearest accessible black area, then looks for the next one.

On foot, the scout pauses for a drink from an available vessel when stamina falls. It uses the threshold in the auto-drink settings, or 50% when that setting is **Off**. When retreating from an attacking animal, it switches to running if available and restores the previous speed when it stops.

### Scout on horseback

You can start **Explore uncharted areas on foot** while already riding a horse. The scout then rides over dry ground. Dismount to start the other land modes.

The scout stops when either Pony Power or horse satiety reaches **25%**. Under **When the horse needs rest or food**, choose **Stop in place**, **Log out of the game**, or **Travel back to your hearth fire**. **Stop in place** is the default. The scout waits in place while the horse meters load.

## Animals and stopping

The boat modes offer peace and look for a safe way to retreat when an animal attacks. With auto-logout disabled, the boat in **Along the shore** mode tries to go around the attack site after combat and rejoin the shore farther along the original course. It stops if it cannot find a safe bypass.

In **Along the shore** mode, the boat can use a protected deep channel past a badger, boar, brown bear, or moose that stays on the bank or in shallow water. If the animal starts combat, the scout offers peace and continues in verified deep water with room between the boat and the shallows. A walrus or another swimming attacker triggers a retreat.

Click **Stop** or press **Esc** to stop manually and leave your character in the game.

| Modes | Auto-logout on automatic stop |
| --- | --- |
| **Collect samples by boat** | The character stays in the game after an automatic stop. |
| **Explore on foot** | Shares one setting across the three modes. It is on by default. |
| **Scout along an edge by boat**, **Explore uncharted areas by boat**, **Explore uncharted areas on foot** | Each mode has its own setting. It is off by default. A stop caused by low horse meters follows the selected horse action. |

The server confirms logout. Active combat can prevent it. Check System chat if the client reports that logout was unconfirmed.

## Travel to a point on the map

Right-click a point on the world map. Use **Sail here** aboard a boat or **Walk here** on foot. The route window opens immediately and movement begins once the route is ready. Click **Pause** aboard or **Stop walking** on foot to interrupt planning or movement. For an unexplored destination, the client heads to the reachable edge of known terrain and updates the route as more tiles load. Both modes estimate the time to the destination from your speed and the remaining route. For an unexplored destination, the estimate covers the route to the edge of known terrain.

After a swimming animal attacks, **Sail here** retreats until combat ends, then tries to continue to the same destination around the attack site. In deep rivers it uses the same bank-animal checks as the shallows scout.

If a planned turn enters the shallows near a bank animal, the boat looks for a detour through the deep channel. While nearby animals block safe passage, the route stays active and waits for a way through.

**Sail here** prefers deep water when plotting a route. It can use shallows when the deep-water detour is too long, the destination is shallow, or the shallows are the only passage. The deepest ocean tiles remain impassable.

At arrival, the **Log out on arrival** checkbox controls whether the client requests logout. If there is no safe detour or the next map area has not loaded after 25 seconds, **Sail here** first looks for a clear route to verified deep water. If attacked during withdrawal or while waiting to log out, the boat offers peace and keeps retreating until combat ends, then requests logout from a safe position. **Walk here** waits for combat to end before requesting logout after this kind of stop.

**Pause** stops the boat and keeps the route window open. You can steer manually, then click **Continue** to replot the route to the same destination from your current position. Pausing cancels logout retries. Close the window to cancel the route.

In the regular expedition panel, **Map squares revealed** shows the area in 100×100 map squares. **Distance in map squares** measures the distance in square widths. Hover over either counter for the value in game tiles. The map shows planned routes in green and recorded trails in red.
