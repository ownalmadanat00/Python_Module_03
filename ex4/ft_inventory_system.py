import sys


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = {}

    for parameter in sys.argv[1:]:
        parts = parameter.split(":")

        if len(parts) != 2 or parts[0] == "":
            print(f"Error - invalid parameter '{parameter}'")
            continue

        item = parts[0]

        if item in inventory:
            print(f"Redundant item '{item}' - discarding")
            continue

        try:
            quantity = int(parts[1])
        except ValueError as error:
            print(f"Quantity error for '{item}': {error}")
            continue

        inventory[item] = quantity

    print(f"Got inventory: {inventory}")
    items = list(inventory.keys())
    print(f"Item list: {items}")

    total = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total}")

    for item in inventory:
        if total == 0:
            percentage = 0.0
        else:
            percentage = inventory[item] / total * 100
        print(f"Item {item} represents {round(percentage, 1)}%")

    if len(inventory) == 0:
        print("Inventory is empty.")
    else:
        first_item = True
        most_item = ""
        least_item = ""
        most_quantity = 0
        least_quantity = 0

        for item in inventory:
            quantity = inventory[item]

            if first_item:
                most_item = item
                least_item = item
                most_quantity = quantity
                least_quantity = quantity
                first_item = False
            else:
                if quantity > most_quantity:
                    most_item = item
                    most_quantity = quantity
                if quantity < least_quantity:
                    least_item = item
                    least_quantity = quantity

        print(
            f"Item most abundant: {most_item} "
            f"with quantity {most_quantity}"
        )
        print(
            f"Item least abundant: {least_item} "
            f"with quantity {least_quantity}"
        )

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
