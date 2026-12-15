# Cookbook

![](../images/xtensions/cookbook-reference.png){ .xtension-icon } Open **Xtensions → Journals → Cookbook reference**. Look up dishes in Reference, compare portions in Food planner, and use Top recipes to choose what to cook.

## Reference

Search by dish or ingredient. Select an attribute to rank dishes by its FEP per ‰ of hunger, and enter a quality for the estimate. Expand a dish to compare variants. The card shows the source and, when available, the update date. Use the star to save a favorite. Double-click an unlocked dish to open its crafting recipe.

![Cookbook reference with a recipe table and dish details](../images/cookbook-1.png)

## Food planner

Choose an attribute and food quality. The card estimates servings, total hunger, and the chance to gain that attribute from your current FEP bar. Open the cookbook while seated to read table bonuses. The account verification, subscription, and table settings can also be entered manually.

![Food planner showing servings and the forecast](../images/cookbook-food-planner.png)

## Top recipes

Choose an attribute and the expected quality. See up to five recipes your character knows, ranked by chance and then hunger cost. Double-click a recipe to open it in the crafting menu.

![Top recipes for the selected attribute](../images/cookbook-top-recipes.png)

## Balance

Compare base attributes against the median, average, or highest value. Click an attribute chip to include it in the comparison. Use **Food planner** or **Top recipes** on a card to open that tab for the attribute.

Once the target is reached, the cards show every included attribute, its next level, and an example dish from the reference.

![Base attribute chart and recommendations](../images/cookbook-balance.png)

## Recipe sources

- The default book is HafenGo. It reads the same public recipes as the website and adds your own observations locally. It works offline with the last saved catalogue or the bundled snapshot. **Update list** refreshes the catalogue, and **Website** opens it.
- Use **All worlds**, **W16**, **W16.2**, or **Untagged** to filter the reference, Food planner, and Top recipes. **Untagged** shows recipes without a recorded world.
- Select Kitten Rider in **Integrations** to read its public book. Sending observations requires the separate food-sharing checkbox. Dafels accepts observations through a link for your organization and its book is available on the Dafels website. [Food uploads](integrations.md#food-uploads)

The built-in [Kitten Rider Cookbook](https://cookbook.kittenrider.com/) snapshots are from 5 December 2026. Data is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). HafenGo estimates values at the selected quality.

## Hunger, satiation and FEP forecasts

The planner uses your current FEP bar, food efficacy, satiations, and account and table bonuses. Away from a table, eating below 8000% energy restores energy.

<details markdown="1">
<summary>How the forecast is calculated</summary>

- **Energy and satiety.** Away from a table, eating below 8000% energy only restores energy. FEP, satiety and satiation stay the same. This was checked in W16 with a Q308 carrot. FEP and portion estimates are available from 8000% energy or during a feast. Below that threshold away from a table, the cookbook displays an energy-only banner and the energy each portion restores.
- **Per portion.** Relative to Q10, FEP scales with the square root of Q/10 and hunger cost with the fourth root. At Q40 the multipliers are ×2 and ×1.41, and at Q160 they are ×4 and ×2. The planner applies the dish's current satiation multiplier to both FEP and hunger cost. The character sheet displays the rounded satiation *penalty*. A 38% penalty leaves about 62% of the dish's effectiveness. The game reports **Satiety** in ‰ and **Food efficacy** as a separate FEP multiplier.
- **Account and table bonuses.** Verification gives ×1.20 FEP, subscription gives ×1.30, and both together give ×1.50. With both bonuses, a Q308 carrot eaten away from a table in W16 gave +16.71 FEP against a forecast of +16.70. At a table, a food event bonus of +34% means ×1.34 FEP and a hunger modifier of 23% means ×0.23 hunger cost. A Q308 carrot at that table gave +18.49 FEP and about +0.0835 ‰ satiety against a forecast of +18.42 FEP and +0.0824 ‰. The forecast uses the percentages displayed in the table window. [Official account bonus announcement](https://www.havenandhearth.com/forum/viewtopic.php?p=700991#p700991)
- **Multiple portions.** The planner divides the remaining meter by FEP per portion and rounds up. The card estimates excess FEP from the final portion and the chance of gaining the chosen attribute. The estimate holds food efficacy, satiation and meter size constant. These values can change while you eat, so the estimate is marked ≈.

</details>

### W16 salted carrot test

<details markdown="1">
<summary>Measurements</summary>

An ordinary Q308 carrot raised the carrot penalty from 36.81% to 38.08% (+1.263 percentage points). A salted Q308 carrot eaten by the same character raised it from 38.08% to 38.22% (+0.143 points). The server also raised the separate salt penalty from 27.72% to 29.57% (+1.851 points). Multiplying both starting satiation factors for the salted portion predicts +10.10 FEP and +0.211 ‰. The server gave +10.12 FEP and about +0.211 ‰.

The cookbook forecast does not yet include separate salt satiation. Measuring the effect of salt on the increase in the carrot penalty still requires matching starting conditions.

</details>
