# Combat assistance

## Animal auto-combat

Enable **Auto-combat against animals** under **Combat settings**. During an
ongoing fight with an animal, it uses attacks, defenses and maneuvers from
your active combat school.

![Animal combat interface](../images/combat-ui.jpg)

## Sword auto-combat

1. In **Character Sheet → Martial Arts & Combat Schools**, add **Chop** and at least one initiative move: **Take Aim** or **Low Blow**. Select a school slot and click **Save**, or **Load** an existing school with the required moves.
2. Turn on **Auto** in combat or **Auto-combat against animals** in the settings.
3. Start a fight with an animal and equip a sword. Switching from a bow to a sword during the fight also starts this mode when the active deck is ready. At zero initiative it uses the first ready initiative move in the deck, then uses Chop after the server confirms the initiative and the cooldown ends.

If the school is missing a move for the sword rotation, the client suggests
what to add and continues with the available moves.
Add **Sideswipe** to let the client use a much larger yellow opening
without spending initiative.

## Bow shooting

With a hunter's or ranger's bow equipped, **Shoot target** makes one shot at the
current animal opponent. The helper activates Shoot and confirms the animal when
the server's aim cursor appears. No second manual target click is needed. Every
shot requires a new button press: there is no repeated shooting, retry loop or
automatic resume after movement or recovery. Move, board your boat and approach
the shore yourself; press Shoot target when you are stationary and ready.

The screen button remains available during combat. **6** also fires one shot
while fighting with a bow; change it under **Key bindings → Combat → Shoot target**.
The native deck keys **1–5 and Q W E R T** keep their usual actions. Outside a bow
fight, 6 retains its numeric hotbar action. Holding the shortcut does not repeat
shots. The shooting action has been removed from Xtensions. Without a selected
animal, Shoot target asks you to choose one in the world.
Right-click or Escape cancels selection. Existing peace offers do not hide the
selected animal. Player targets are excluded. Once the shot finishes, its aim
cursor is cancelled so the next ground click moves normally. Starting movement
also cancels an unfinished shot before sending the movement command.

The neighboring weapon button changes with your equipment:

- **Draw sword** replaces the held bow with a sword from your inventory or nested bags.
- **Draw bow** brings a carried bow back into your hands.
- **Put away bow** stores the bow when you have no carried sword.

Weapon changes happen only on a button press. The helper waits for item receipts
and returns the displaced weapon to available bag space. It never drops weapons
on the ground. Make room before switching; if bag space disappears mid-switch,
place the held item manually. Escape stops pending switch steps. Bow entry
releases inherited combat actions and pauses melee assistance without changing
the Auto setting. Manual combat cards and weapon shortcuts retain their usual behavior.

A bow in your hands, inventory or belt shows your total carried arrows. A quiver
shows its own contents. The tooltip lists quantities and average quality by arrow type.

![Bow combat: shooting from range](../images/combat-bow.png)

![Total arrows on the equipment strip and the arrow tooltip](../images/arrows-left.png)

## Xtensions combat commands

![](../images/xtensions/combat-tools.png){ .xtension-icon } **Xtensions → Combat**

- ![](../images/xtensions/aggro-nearest-wild.png){ .xtension-icon } Attack nearest eligible target
- ![](../images/xtensions/mark-next-wild.png){ .xtension-icon } Mark the next wild animal
- ![](../images/xtensions/attack-marked-wild.png){ .xtension-icon } Attack the marked animal
- ![](../images/xtensions/shoot-marked-wild.png){ .xtension-icon } Shoot the marked animal
- ![](../images/xtensions/clear-player-damage.png){ .xtension-icon } Clear player damage
- ![](../images/xtensions/clear-all-damage.png){ .xtension-icon } Clear all damage
- ![](../images/xtensions/combat-school-1.png){ .xtension-icon } ![](../images/xtensions/combat-school-2.png){ .xtension-icon } ![](../images/xtensions/combat-school-3.png){ .xtension-icon } ![](../images/xtensions/combat-school-4.png){ .xtension-icon } ![](../images/xtensions/combat-school-5.png){ .xtension-icon } Activate saved combat school 1–5

## Compact interface

The compact combat interface temporarily hides nonessential windows and widgets so you can focus on the fight. Press **Alt+Space** to toggle compact UI, including outside combat.

![The full interface before the fight](../images/combat-before.png)

![Compact combat interface](../images/combat-started.png)

[Interface customization](interface.en.md) · [Back to features](../index.md#features)
