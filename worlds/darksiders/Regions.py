from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, EntranceType, Region

from .Utils import json_read

if TYPE_CHECKING:
    from .World import DSWorld

def create_regions_from_json(world: DSWorld, filename) -> None:

    region_json = json_read(filename)

    for region, _ in region_json.items():
        new_region = Region(region, world.player, world.multiworld)
        world.multiworld.regions += [new_region]

def create_entrances_from_json(world: DSWorld, filename) -> None:

    region_json = json_read(filename)

    for region, region_data in region_json.items() :
        if "entrances" in region_data :
            this_region = world.get_region(region)
            for entrance_name, entrance_data in region_data.get("entrances").items() :
                entrance_type: int
                if entrance_data.get("entrance type") and entrance_data.get("entrance type") == 2:
                    entrance_type = EntranceType.TWO_WAY
                else:
                    entrance_type = EntranceType.ONE_WAY
                new_entrance = Entrance(world.player, name = entrance_name, parent = this_region, randomization_type = entrance_type)
                this_region.exits.append(new_entrance)
                new_target = world.get_region(entrance_data.get("vanilla target"))
                new_entrance.connect(new_target)

def create_and_connect_regions(world: DSWorld) -> None:

    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world: DSWorld) -> None:

    create_regions_from_json(world, "Anvil Ford.json")
    create_regions_from_json(world, "Ashlands.json")
    create_regions_from_json(world, "Black Throne.json")
    create_regions_from_json(world, "Broken Stairs.json")
    create_regions_from_json(world, "Crossroads.json")
    create_regions_from_json(world, "Choking Grounds.json")
    create_regions_from_json(world, "Drowned Pass.json")
    create_regions_from_json(world, "Dry Road.json")
    create_regions_from_json(world, "Eden.json")
    create_regions_from_json(world, "Hollows.json")
    create_regions_from_json(world, "Iron Canopy.json")
    create_regions_from_json(world, "Leviathan Drift.json")
    create_regions_from_json(world, "Library.json")
    create_regions_from_json(world, "Menu.json")
    create_regions_from_json(world, "Scalding Gallow.json")
    create_regions_from_json(world, "Serpent Holes.json")
    create_regions_from_json(world, "Twilight Cathedral.json")
    create_regions_from_json(world, "Ennemies.json")
    create_regions_from_json(world, "Bosses.json")

def connect_regions(world: DSWorld) -> None:

    create_entrances_from_json(world, "Anvil Ford.json")
    create_entrances_from_json(world, "Ashlands.json")
    create_entrances_from_json(world, "Broken Stairs.json")
    create_entrances_from_json(world, "Black Throne.json")
    create_entrances_from_json(world, "Choking Grounds.json")
    create_entrances_from_json(world, "Crossroads.json")
    create_entrances_from_json(world, "Drowned Pass.json")
    create_entrances_from_json(world, "Dry Road.json")
    create_entrances_from_json(world, "Eden.json")
    create_entrances_from_json(world, "Iron Canopy.json")
    create_entrances_from_json(world, "Hollows.json")
    create_entrances_from_json(world, "Leviathan Drift.json")
    create_entrances_from_json(world, "Library.json")
    create_entrances_from_json(world, "Menu.json")
    create_entrances_from_json(world, "Scalding Gallow.json")
    create_entrances_from_json(world, "Serpent Holes.json")
    create_entrances_from_json(world, "Twilight Cathedral.json")
    create_entrances_from_json(world, "Ennemies.json")
    create_entrances_from_json(world, "Bosses.json")
