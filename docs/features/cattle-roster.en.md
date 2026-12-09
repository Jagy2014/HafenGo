# Cattle Roster

![](../images/xtensions/cattle-roster.png){ .xtension-icon }

Open **Xtensions → Journals → Cattle Roster**. The illustrated tabs show all remembered animals by species. Use the pen selector to see which animals are in a particular enclosure.

![Cattle Roster grouped by pen and sex](../images/cattle-roster-2.png)

## Managing animals

The bottom toolbar contains **Select all**, **Select none**, **Forget selected**, **Memorize all**, **Butcher immediately**, and **Auto-remove dead**. **Slaughter selected** and **Configure pen** sit on the right.

Enable **Name by quality and color by age** before clicking **Memorize all**. Newly memorized animals with editable details get a name such as `F185-190`. Adults are marked green and young animals yellow. `F` means female, `M` means male, and the numbers are the animal's quality and breeding quality.

Click **Configure pen** to open the saved pen list. To draw a new boundary in the world, choose **Add livestock pen**. You can save several pens for the same species. The roster and milk collection share the same list. Use **Manage pens** to rename a pen or edit its boundaries.

Opening the roster inside a saved pen selects that pen and its species tab. The roster follows you when you enter another saved pen. If you manually switch species while standing in a pen, the roster can select the nearest saved pen for that species and show both pen names. Every tab shows all remembered animals of its species. Animals in the selected pen are at the top with a gold stripe. Other animals appear under **Not in this pen**. Each section shows males first and females after a blank row. With **All livestock** selected, that grouping applies to the whole tab. Column sorting works within each group. Memorizing livestock and slaughtering checked animals are limited to the selected pen.

## Breeding score

Click **Help** in the top-right corner of the roster for instructions and a dairy herd example.

Within each group, animals are sorted from highest to lowest breeding score by default. Scores appear in the last column. Click the **Breeding score** header to reverse the sort order. With all boxes cleared, the score uses quality and breeding quality. Breeding quality carries 60% of the weight for males and 30% for females.

Check the boxes under the trait icons to recalculate the score. For milk, meat and wool, quality and quantity have separate boxes. Selected traits split half the weight equally, with the other half coming from the base score. In narrow windows, scroll horizontally to reach the remaining columns.

The 100-point reference is calculated from animals of the same species and sex across the tab. Hover over the score to see each trait's weight, value and contribution. A star marks the highest score for each sex in the section, or an animal that leads in a counted trait.

![Trait selection and the breeding score column](../images/cattle-roster-4.png)

![Tooltip with the breeding score breakdown](../images/cattle-roster-3.png)

## Slaughter and butchering

Select the pen, check the animals you want to slaughter, and click **Slaughter selected**. Enable **Butcher immediately** beforehand to have the assistant butcher each animal after slaughter.

![Actions along the bottom of the Cattle Roster](../images/cattle-roster.png)

### Slaughter warning

If slaughter would leave young animals in the selected pen without an adult female of the same species, the client asks for confirmation. Choose **Continue** to start or **Cancel** to return to the roster. The check includes loaded animals that have yet to be memorized.

### Automatically remove slaughtered animals

Enable **Auto-remove dead** to remove entries once the server marks the animal as dead.

[Back to features](../index.md#features)
