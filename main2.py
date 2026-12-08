"""Start Greenhouse After Dark with python main.py."""
import random

import main
import scenes
from models import Damper, Fertilizer, Flowers, Location, Player, Vine


def build_world():
# Match the original order so later scenes still follow earlier decisions.
# Each entry holds the room name, its description, and the function to run there.
    stations = [
        ("Entrance planter", "The wrist monitor is waking the flowers.", scenes.display_Scenario_1),
        ("Control terminal", "The lighting instructions have been altered.", scenes.display_Scenario_2),
        ("Silver passage", "Hooked leaves crowd the walkway.", scenes.display_Scenario_3),
        ("Fertilizer store", "Something small is taking supplies.", scenes.display_Scenario_4),
        ("Ventilation shaft", "A voice carries through the duct.", scenes.display_Scenario_5),
        ("Observation glass", "A hand appears behind the partition.", scenes.display_Scenario_6),
        ("Planting beds", "Neighboring plants share a growing space.", scenes.display_Scenario_7),
        ("Irrigation bay", "A sweet smell drifts over the water.", scenes.display_Scenario_8),
        ("Oxygen outlet", "The crew depends on this delivery line.", scenes.display_Scenario_9),
        ("Morning console", "The daytime program is about to start.", scenes.display_Scenario_10),
    ]
# Build one Location object per station. The underscore skips the scene function here.
    rooms = [Location(name, description) for name, description, _ in stations]
# Save the functions under their room names. We call them later when the player types scene.
    encounters = {name: scene for name, _, scene in stations}
# rooms[1:] starts at the second room, so zip pairs each room with its neighbor.
    for current, following in zip(rooms, rooms[1:]):
        current.exits["forward"] = following
        following.exits["back"] = current
# Room indexes start at zero: the entrance is 0 and the fertilizer store is 3.
    rooms[0].items.append(Damper("Monitor damper", "Muffles future disturbances."))
    rooms[3].items.append(Fertilizer("Fertilizer packet", "Restores 3 Garden Points."))
    rooms[2].hazard = Flowers("Listening flowers")
    rooms[7].hazard = Vine("Black vine")
    return rooms[0], encounters


def manage_supplies(player):
    room = player.location
    # Number each list from 1 so the player can type take 1 or use 1.
    for index, item in enumerate(room.items, 1):
        print(f"Take {index}: {item.name} — {item.description}")
    for index, item in enumerate(player.inventory, 1):
        print(f"Use {index}: {item.name} — {item.description}")
    if not room.items and not player.inventory:
        print("You have no supplies here or in your pack.")
        return
# For example, 'TAKE 1' becomes ['take', '1']. Pressing Enter gives an empty list.
    answer = input("Enter 'take 1', 'use 1', or press Enter to return: ").lower().split()
    if not answer:
        return
    if len(answer) == 2 and answer[0] in ("take", "use"):
# Look up take commands in the room and use commands in the player's pack.
        items = room.items if answer[0] == "take" else player.inventory
        for number, item in enumerate(items, 1):
# The typed number is text, so compare it with the displayed number as text.
            if answer[1] == str(number):
                if answer[0] == "take":
                    player.take(item)
                    print(f"Packed {item.name}.")
                else:
# Each item handles its own effect and returns a message for the player.
                    print(item.use(player))
                return
    print("Choose an action and number shown above.")


def main():
    scenes.display_title()
    name = input("Enter your name: ").strip()
# Ask again if the player pressed Enter or typed only spaces.
    while not name:
        name = input("Please enter a name: ").strip()
    player = Player(name)
    print(f"Player: {player.name}")
    scenes.display_introduction()
    scenes.display_game_directions()
    start, encounters = build_world()
# Rooms use this random generator to decide whether a first-visit hazard happens.
    rng = random.Random()
    start.enter(player, rng)
    while True:
        room = player.location
        print(f"\n{room.name} — {room.description}")
# Cleared rooms stay cleared even when the player revisits them.
        actions = ["supplies", "stats"]
        if not room.completed:
            actions.append("scene")
# Backtracking is allowed wherever a back exit exists. Forward opens after the scene.
        actions.extend(direction for direction in room.exits
                       if direction == "back" or room.completed)
# At the entrance, scene starts the decision, stats shows Garden Points and Noise Marks,
# and supplies opens the pack. Converting to lowercase also accepts SCENE.
        action = input(f"Type one option ({' / '.join(actions)}) and press Enter: ").strip().lower()
#"At the entrance, the player will see Type one option (supplies / stats / scene) and press Enter:. 
#Typing SCENE starts the first decision.
#Typing STATS shows your garden and noise level
#Typing SUPPLIES look for useful items or use something from your pack.
        if action not in actions:
            print("Choose one of the listed actions.")
        elif action == "stats":
            scenes.display_stats(player.garden_points, player.noise_marks)
        elif action == "supplies":
            manage_supplies(player)
        elif action == "scene":
# Find this room's story function and pass it the same player so score changes carry over.
            encounters[room.name](player)
            room.completed = True
# Only the final room has no forward exit. Finishing it ends the exploration loop.
            if "forward" not in room.exits:
                break
        else:
            room.exits[action].enter(player, rng)
    scenes.display_ending(player)

# Start the game when this file is run directly. Importing it only defines the functions.
if __name__ == "__main__":
    main()