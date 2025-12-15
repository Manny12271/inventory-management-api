inventory = []
current_id = 1

def get_all_items():
    return inventory

def get_item(item_id: int):
    return next((item for item in inventory if item["id"] == item_id), None)

def add_item(item: dict):
    global current_id
    item["id"] = current_id
    current_id += 1
    inventory.append(item)
    return item

def update_item(item_id: int, updates: dict):
    item = get_item(item_id)
    if item:
        item.update(updates)
    return item

def delete_item(item_id: int):
    global inventory
    inventory = [item for item in inventory if item["id"] != item_id]
