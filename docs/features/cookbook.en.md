# Cookbook

Open **Xtensions → Journals → Cookbook reference**. Look up dishes in Reference, compare portions in Food planner, and use Top recipes to choose what to cook.

## Reference

![Cookbook reference with a recipe table and dish details](../images/cookbook-1.png)

Search by food or ingredient. Exact dish names appear first. Then select an attribute to rank recipes by its FEP per ‰ of hunger. Enter an item quality to compare its estimated values with Q10. The table and recipe card show native food icons. Double-click a name in the table to open its recipe in the crafting window when the character has unlocked it. The card lists +1 and +2 FEP separately, along with ingredients, world and source. If an observation lacks an ingredient list, the card shows the base recipe requirements from Ring of Brodgar where available. Matching recipes from your world take priority. Cards identify data from other worlds or without a world tag.

The **W16**, **W16.2**, and **Untagged** filters apply across recipe tabs and catalogue sources. All three are enabled by default. The footer shows the result count, the checkboxes, and the number of recipes from each world in the selected source. If a dish has variants from both worlds, both are available in the reference. The card keeps the original world and source, and forecasts for entries unconfirmed in the current world are estimates.

Click the star on a recipe card to add or remove a dish from **Favorites**. When starred dishes match the filters, a collapsed **Favorites** section appears above the results. Starred dishes stay in the regular list until you expand the section to move them to the top. Stars are saved across launches and apply to dish variants across sources and worlds.

## Food planner

![Food planner showing servings and the forecast](../images/cookbook-food-planner.png)

In **Food planner**, select an attribute and the quality of the dish. The attribute selector is to the left of search. The quality field follows the food event bonus. Its FEP and hunger multipliers appear alongside current satiety. The list sorts by the selected attribute’s FEP per ‰ of hunger, weighting +2 events twice for that ranking.

The food event meter, its event breakdown, satiety and food efficacy update from the game. The card shows the target chance above separate tiles for FEP per portion, the number of portions, total hunger cost, satiety after eating, and excess FEP. The chance includes FEP already in the meter. Exact dish names appear first in planner search, even if the food gives a different attribute. Hover over the meter for a rough estimate of different foods eaten, based on the meter reduction. The card shows reference satiation groups for dishes with known ingredients.

**Food planner** shows account verification and subscription checkboxes alongside the table's hunger modifier and food event bonus. The planner reads all four values from the game. Change any of them to preview a meal. Closing the cookbook clears manual values. Both percentages default to 0 away from a table. Enter table percentages to preview a feast. The table fields refresh when you open, switch or close tables.

## Top recipes

![Top recipes for the selected attribute](../images/cookbook-top-recipes.png)

In **Top recipes**, choose an attribute and the expected quality of the finished dish. The list shows up to five recipes available in the character’s crafting menu. Each row estimates the portions needed to fill the current meter, the chance of gaining the selected attribute, and the total hunger cost. The highest chances come first, with lower hunger cost breaking ties. Double-click a dish name to open its crafting recipe. The card lists ingredients so you can check what you have before cooking.

## Balance

![Base attribute chart and recommendations](../images/cookbook-balance.png)

**Balance** charts your base attributes and shows which lag behind the median, average or highest selected value. Click an attribute chip to include it or exclude it from the calculation. Exclusions are saved per character and world. Each recommendation has **Food planner** and **Top recipes** buttons that open the corresponding tab with that attribute selected.

## Sources and imports

HafenGo includes catalogues for W16 and W16.2. Choose a source in the row above the tabs. **Update list** fetches the current world from **HafenGo** or **Kitten Rider**. For local files, choose **Custom source → Import**. The client supports Dafels **Export Cookbook** version 1 and `food-info2.json`. Recipes from `food-info2.json` appear as **Untagged** in **Reference**. After import, the client shows the total number of variants and how many are confirmed in the current world. The wiki data file is a recipe supplement. Imports update the local custom catalogue. The separate **Dafels JSON** source opens the previously saved Dafels catalogue. Custom source starts empty until you import a file. The reference is available with uploads disabled. **Website** opens the selected cookbook.

The **HafenGo** source contains recipes on first launch. It combines the bundled Kitten Rider snapshots with a `food-info2.json` snapshot. The reference keeps conflicting values from the dump under **Untagged**. A local Dafels import takes precedence over the bundled dump.

Food data by [Kitten Rider Cookbook](https://cookbook.kittenrider.com/) and its contributors, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The bundled snapshots are dated December 5, 2026. HafenGo removed per-observation qualities from the bundled data and calculates the displayed comparisons.

To contribute observations, see [food uploads](integrations.md#food-uploads).

## Hunger, satiation and FEP forecasts

- **Energy and satiety.** Away from a table, eating below 8000% energy only restores energy. FEP, satiety and satiation stay the same. This was checked in W16 with a Q308 carrot. FEP and portion estimates are available from 8000% energy or during a feast. Below that threshold away from a table, the cookbook displays an energy-only banner and the energy each portion restores.
- **Per portion.** Relative to Q10, FEP scales with the square root of Q/10 and hunger cost with the fourth root. At Q40 the multipliers are ×2 and ×1.41, and at Q160 they are ×4 and ×2. The planner applies the dish's current satiation multiplier to both FEP and hunger cost. The character sheet displays the rounded satiation *penalty*. A 38% penalty leaves about 62% of the dish's effectiveness. The game reports **Satiety** in ‰ and **Food efficacy** as a separate FEP multiplier.
- **Account and table bonuses.** Verification gives ×1.20 FEP, subscription gives ×1.30, and both together give ×1.50. With both bonuses, a Q308 carrot eaten away from a table in W16 gave +16.71 FEP against a forecast of +16.70. At a table, a food event bonus of +34% means ×1.34 FEP and a hunger modifier of 23% means ×0.23 hunger cost. A Q308 carrot at that table gave +18.49 FEP and about +0.0835 ‰ satiety against a forecast of +18.42 FEP and +0.0824 ‰. The forecast uses the percentages displayed in the table window. [Official account bonus announcement](https://www.havenandhearth.com/forum/viewtopic.php?p=700991#p700991)
- **Multiple portions.** The planner divides the remaining meter by FEP per portion and rounds up. The card estimates excess FEP from the final portion and the chance of gaining the chosen attribute. The estimate holds food efficacy, satiation and meter size constant. These values can change while you eat, so the estimate is marked ≈.

### W16 salted carrot test

An ordinary Q308 carrot raised the carrot penalty from 36.81% to 38.08% (+1.263 percentage points). A salted Q308 carrot eaten by the same character raised it from 38.08% to 38.22% (+0.143 points). The server also raised the separate salt penalty from 27.72% to 29.57% (+1.851 points). Multiplying both starting satiation factors for the salted portion predicts +10.10 FEP and +0.211 ‰. The server gave +10.12 FEP and about +0.211 ‰.

The cookbook forecast does not yet include separate salt satiation. Measuring the effect of salt on the increase in the carrot penalty still requires matching starting conditions.
