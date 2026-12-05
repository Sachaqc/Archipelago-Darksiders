from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location

from .Utils import json_read

if TYPE_CHECKING:
    from .World import DSWorld

def create_location_table_from_json(filename: str) -> None:

    region_json = json_read(filename)

    for _, region_data in region_json.items() :
        if "locations" in region_data :
            for location, location_data in region_data.get("locations").items() :
                LOCATION_NAME_TO_ID[location] = location_data.get("ID")
                LOCATION_NAME_TO_ITEM[location] = location_data.get("vanilla item")

def get_location_list_from_json(world: DSWorld, filename) -> list[Location]:

    region_json = json_read(filename)
    location_list = []

    for region, region_data in region_json.items() :
        if "locations" in region_data :
            for location, _ in region_data.get("locations").items() :
                if location in (region_location.name for region_location in list(world.get_region(region).get_locations())) :
                    location_list.append(world.get_location(location))

    return location_list

def create_locations_from_json(world: DSWorld, filename) -> None:

    vanilla_locations = []

    if world.options.armor == "vanilla" :
        vanilla_locations.extend(ABYSSAL_ARMOR_PIECES_LOCATIONS)
    if world.options.artifacts == "vanilla" :
        vanilla_locations.extend(ARTIFACTS_LOCATIONS)
    if world.options.dungeon_items == "vanilla" :
        vanilla_locations.extend(DUNGEON_ITEMS_LOCATIONS)
    if world.options.hearts == "vanilla" :
        vanilla_locations.extend(HEARTS_LOCATIONS)
    if world.options.keys == "vanilla" :
        vanilla_locations.extend(KEYS_LOCATIONS)
    if world.options.sword == "vanilla" :
        vanilla_locations.extend(ARMAGEDDON_LOCATIONS)
    if world.options.scythe == "vanilla" :
        vanilla_locations.extend(SCYTHE_LOCATIONS)
    if world.options.moves == "vanilla" :
        vanilla_locations.extend(MOVES_LOCATIONS)

    region_json = json_read(filename)

    for region, region_data in region_json.items() :
        if "locations" in region_data :
            this_region = world.get_region(region)
            filtered_locations = [location for location, _ in region_data.get("locations").items() if location not in vanilla_locations]
            if filtered_locations :
                region_locations = get_location_names_with_ids(location_names = filtered_locations)
                this_region.add_locations(locations = region_locations, location_type = DSLocation)

LOCATION_NAME_TO_ID = {}
LOCATION_NAME_TO_ITEM = {}

create_location_table_from_json("Anvil Ford.json")
create_location_table_from_json("Ashlands.json")
create_location_table_from_json("Black Throne.json")
create_location_table_from_json("Broken Stairs.json")
create_location_table_from_json("Choking Grounds.json")
create_location_table_from_json("Crossroads.json")
create_location_table_from_json("Drowned Pass.json")
create_location_table_from_json("Dry Road.json")
create_location_table_from_json("Eden.json")
create_location_table_from_json("Hollows.json")
create_location_table_from_json("Iron Canopy.json")
create_location_table_from_json("Leviathan Drift.json")
create_location_table_from_json("Library.json")
create_location_table_from_json("Menu.json")
create_location_table_from_json("Scalding Gallow.json")
create_location_table_from_json("Serpent Holes.json")
create_location_table_from_json("Twilight Cathedral.json")
create_location_table_from_json("Ennemies.json")
create_location_table_from_json("Bosses.json")

ABYSSAL_ARMOR_PIECES_LOCATIONS = {}
ARTIFACTS_LOCATIONS = {}
DUNGEON_ITEMS_LOCATIONS = {}
HEARTS_LOCATIONS = {}
KEYS_LOCATIONS = {}
ARMAGEDDON_LOCATIONS = {}
SCYTHE_LOCATIONS = {}
MOVES_LOCATIONS = {}

item_json = json_read("Items.json")

ABYSSAL_ARMOR_PIECES_LOCATIONS = {location: item for location, item in LOCATION_NAME_TO_ITEM.items() if item in item_json.get("Abyssal Armor")}
ARTIFACTS_LOCATIONS = {location: item for location, item in LOCATION_NAME_TO_ITEM.items() if item in item_json.get("Artifacts")}
DUNGEON_ITEMS_LOCATIONS = {location: item for location, item in LOCATION_NAME_TO_ITEM.items() if item in {"Map", "Hoardseeker"}}
HEARTS_LOCATIONS = {location: item for location, item in LOCATION_NAME_TO_ITEM.items() if item == "Heart of the Chosen"}
BEHOLDER_KEYS = {
    "Black Throne Beholder Key",
    "Broken Stairs Beholder Key",
    "Hollows Beholder Key",
    "Iron Canopy Beholder Key",
    "Twilight Cathedral Beholder Key"
}
KEYS_LOCATIONS = {location: item for location, item in LOCATION_NAME_TO_ITEM.items() if item in BEHOLDER_KEYS}
ARMAGEDDON_LOCATIONS = {location: item for location, item in LOCATION_NAME_TO_ITEM.items() if item in {"Armageddon Blade", "Armageddon Blade Shard"}}
SCYTHE_LOCATIONS = {location: item for location, item in LOCATION_NAME_TO_ITEM.items() if item in {"Hellraiser", "Harvester"}}
MOVES_LOCATIONS = {location: item for location, item in LOCATION_NAME_TO_ITEM.items() if item in item_json.get("Gauntlet Combos") or item in item_json.get("Scythe Combos") or item in item_json.get("Sword Combos")}

class DSLocation(Location):

    game = "Darksiders"

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:

    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}

def create_all_locations(world: DSWorld) -> None:

    create_regular_locations(world)

def create_regular_locations(world: DSWorld) -> None:

    create_locations_from_json(world, "Anvil Ford.json")
    create_locations_from_json(world, "Ashlands.json")
    create_locations_from_json(world, "Black Throne.json")
    create_locations_from_json(world, "Broken Stairs.json")
    create_locations_from_json(world, "Choking Grounds.json")
    create_locations_from_json(world, "Crossroads.json")
    create_locations_from_json(world, "Drowned Pass.json")
    create_locations_from_json(world, "Dry Road.json")
    create_locations_from_json(world, "Eden.json")
    create_locations_from_json(world, "Hollows.json")
    create_locations_from_json(world, "Iron Canopy.json")
    create_locations_from_json(world, "Leviathan Drift.json")
    create_locations_from_json(world, "Library.json")
    create_locations_from_json(world, "Menu.json")
    create_locations_from_json(world, "Scalding Gallow.json")
    create_locations_from_json(world, "Serpent Holes.json")
    create_locations_from_json(world, "Twilight Cathedral.json")
    create_locations_from_json(world, "Ennemies.json")
    create_locations_from_json(world, "Bosses.json")

    if world.options.hearts == "remove" :
        world.get_region("Scalding Gallow Samael's Prison").locations.remove(world.get_location("Scalding Gallow Trade First Heart of the Chosen"))
        world.get_region("Scalding Gallow Samael's Prison").locations.remove(world.get_location("Scalding Gallow Trade Second Heart of the Chosen"))
        world.get_region("Scalding Gallow Samael's Prison").locations.remove(world.get_location("Scalding Gallow Trade Third Heart of the Chosen"))
        world.get_region("Scalding Gallow Samael's Prison").locations.remove(world.get_location("Scalding Gallow Trade Fourth Heart of the Chosen"))

    if world.options.sword == "remove" or world.options.sword == "progressive" :
        world.get_region("Anvil's Ford").locations.remove(world.get_location("Anvil's Ford Reforge the Blade"))