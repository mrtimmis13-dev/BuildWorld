import json
import os

def get_json(file):
    full_file = os.path.join("recources/data/blocks/", file)
    with open(full_file, "r") as json_file:
        data = json.load(json_file)

        return data

def get_name(file):
    return get_json(file)["name"]

def get_texture(file):
    return get_json(file)["texture"]

def get_id(file):
    return get_json(file)["id"]

def get_inventory(slot):
    full_file = os.path.join("recources/data/gui/inventory.json")
    with open(full_file, "r") as json_file:
        data = json.load(json_file)

    return data["inventory"][slot]