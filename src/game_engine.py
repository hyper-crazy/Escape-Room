from room_data import ROOM


def run_game():
    inventory = set()
    knowledge = set()
    discovered = set()
    power_on = False

    print("\n=== ESCAPE ROOM ===")
    print("You wake up in a locked room.")

    while True:
        print("\n------------------------------")
        print("Inventory:", list(inventory) if inventory else "empty")
        print("Knowledge:", list(knowledge) if knowledge else "none")
        print("Discoveries:", list(discovered) if discovered else "none")
        print("Power:", "ON" if power_on else "OFF")

        menu = {}

        if "note_time" not in inventory:
            menu["D"] = "Desk"

        if "clock_time" not in knowledge:
            menu["C"] = "Clock"

        if "note_series" not in inventory:
            menu["B"] = "Bookshelf"

        if "wall_safe" not in discovered:
            menu["P"] = "Painting"
        elif "key_power" not in inventory:
            menu["W"] = "Wall Safe"

        if "drawer_safe" not in discovered:
            menu["R"] = "Drawer"
        elif "key_exit" not in inventory:
            menu["S"] = "Drawer Safe"

        if "key_power" in inventory and not power_on:
            menu["X"] = "Control Box"

        menu["E"] = "Exit Door"
        menu["Q"] = "Quit"

        print("\nInspect:")
        for k, v in menu.items():
            print(f"[{k}] {v}")

        choice = input("> ").strip().upper()
        if choice not in menu:
            print("Invalid choice.")
            continue

        if choice == "Q":
            break

        if choice == "D":
            print(ROOM["objects"]["desk"]["text"])
            inventory.add("note_time")
            knowledge.add("note_time")

        elif choice == "C":
            print(ROOM["objects"]["clock"]["text"])
            knowledge.add("clock_time")

        elif choice == "B":
            print(ROOM["objects"]["bookshelf"]["text"])
            inventory.add("note_series")
            knowledge.add("note_series")

        elif choice == "P":
            print("A wall safe is revealed.")
            discovered.add("wall_safe")

        elif choice == "W":
            code = input("Enter wall safe code: ").strip()
            if code == ROOM["safe_codes"]["wall_safe"]:
                print("You obtain a power key.")
                inventory.add("key_power")
            else:
                print("Wrong code.")

        elif choice == "R":
            print("You discover a drawer safe.")
            discovered.add("drawer_safe")

        elif choice == "S":
            code = input("Enter drawer safe code: ").strip()
            if code == ROOM["safe_codes"]["drawer_safe"]:
                print("You obtain the exit key.")
                inventory.add("key_exit")
            else:
                print("Wrong code.")

        elif choice == "X":
            print("Power restored.")
            power_on = True

        elif choice == "E":
            if not power_on:
                print("No power to the door.")
                continue
            if "key_exit" not in inventory:
                print("The door is locked.")
                continue

            print("Choose item to use:")
            items = list(inventory)
            for i, item in enumerate(items, start=1):
                print(f"[{i}] {item}")

            sel = input("> ").strip()
            if sel.isdigit() and items[int(sel) - 1] == "key_exit":
                print("🎉 You escaped!")
                break
            else:
                print("That doesn't work.")

        # 🔕 Deduction logic (SILENT – no hints)
        for rule in ROOM["deductions"]:
            if rule["requires"].issubset(inventory | knowledge):
                if rule["produces"] not in knowledge:
                    knowledge.add(rule["produces"])
