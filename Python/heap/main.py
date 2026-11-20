# def create_shopping_list():
#     items = ["milk", "bread", "eggs", "cheese"]
#     print(f"Shopping List:")
#     print(f"{items}")


# create_shopping_list()




def add_item_to_list(shopping_list, item):
    print(f"inside add item_to_list function")
    print(f"item: {shopping_list}")
    shopping_list.append(item)
    print(f"Appended {item},  Updated Shopping List: {shopping_list}")


def remove_item_to_list(shopping_list, item):
    print(f"inside remove item_to_list function")
    print(f"item: {shopping_list}")
    shopping_list.remove(item)
    print(f"Removed {item},  Updated Shopping List: {shopping_list}")


grocery_list = ["milk", "bread", "eggs", "cheese"]
print(f"Intial")
print(f"Initial Shopping List: {grocery_list}")
print(f"address of grocery_list: {id(grocery_list)}")

add_item_to_list(grocery_list, "butter")
remove_item_to_list(grocery_list, "eggs")

print(f"Final")
print(f"Final Shopping List: {grocery_list}")
print(f"address of grocery_list: {id(grocery_list)}")