import sys


def parse_inventory() -> dict[str, int]:
    inventory: dict[str, int] = {}

    for arg in sys.argv[1:]:
        items = arg.split(":")

        if len(items) != 2 or not items[0]:
            print(f"Error - invalid parameter '{arg}'")
            continue
        item_name, quantity = items

        if item_name in inventory:
            print(f"Redundant item '{item_name}' - discarding")
            continue
        try:
            int_quantity = int(quantity)
        except ValueError as error:
            print(f"Quantity error for '{item_name}': {error}")
            continue
        inventory[item_name] = int_quantity
    return inventory


def ft_inventory_system() -> None:
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory()
    print(f"Got inventory: {inventory}")
    item_list = list(inventory.keys())
    print(f"Item list: {item_list}")
    total_quantity = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: "
          f"{total_quantity}")
    if total_quantity != 0:
        for item in inventory:
            quantity = inventory[item]
            percentage = (quantity / total_quantity) * 100
            percentage = round(percentage, 1)
            print(f"Item {item} represents {percentage}%")
    if item_list:
        most_quantity_item = item_list[0]
        least_quantity_item = item_list[0]

        for item in inventory:
            if inventory[item] > inventory[most_quantity_item]:
                most_quantity_item = item
            elif inventory[item] < inventory[least_quantity_item]:
                least_quantity_item = item
        print(f"Item most abundant: {most_quantity_item} "
              f"with quantity {inventory[most_quantity_item]}")
        print(f"Item least abundant: {least_quantity_item} "
              f"with quantity {inventory[least_quantity_item]}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system()
