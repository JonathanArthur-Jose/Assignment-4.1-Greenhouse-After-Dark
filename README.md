# Greenhouse After Dark

https://github.com/JonathanArthur-Jose/Assignment-4.1-Greenhouse-After-Dark/tree/main


Run `python main.py` from this directory using Python 3.8 or later. The game uses the standard library.

Keep the oxygen garden running through ten night-shift decisions. You start with 50 Garden Points and zero Noise Marks. At dawn you need at least 50 points and at most five marks. Enter the words shown in the exploration menu. Choose A, B, or C during a story encounter.

Complete a room's scene to unlock forward travel. You can return for supplies without repeating a scene. Open supplies to take or use a numbered item. A packet feeds a bed once. The reusable damper reduces new noise. Two rooms have a chance of triggering a hazard when first entered.

## Object Model

- Player owns the inventory and current location. Its methods transfer supplies and update garden health and noise together, accounting for equipped gear.
- Location contains item objects, an optional hazard, and exits linked to neighboring Location objects. It remembers visits and completed decisions.
- Item defines the shared use operation. Fertilizer consumes itself after feeding a bed. Damper stays equipped for the shift.
- Hazard defines the shared apply operation. Vine damages garden health. Flowers cause noise that equipment can muffle. The room calls the same operation for either hazard.

## Project structure

- main.py creates the station and runs exploration, navigation, and inventory menus.
- models.py contains the player, supplies, hazards, and location classes.
- scenes.py holds the original story, decision prompts, status display, and endings.

## Limitations and planned development

Progress lasts one session. The story advances in its original order, with free backtracking. A future milestone can save and load the player's inventory, scores, equipment, and room state.
