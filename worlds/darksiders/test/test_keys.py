from ..Locations import BEHOLDER_KEYS, KEYS_LOCATIONS, get_location_list_from_json
from .bases import DSTestBase

class TestKeysRemoved(DSTestBase):
    options = {
        "keys": "remove"
        }

    def test_key_absent(self) -> None:
        for key in BEHOLDER_KEYS:
            self.absent_item(key)

class TestKeysVanilla(DSTestBase):
    options = {
        "keys": "vanilla"
        }

    def test_key_vanilla(self) -> None:
        for key in BEHOLDER_KEYS:
            self.vanilla_item(key, KEYS_LOCATIONS)

class TestKeysRegion(DSTestBase):
    options = {
        "keys": "region"
        }

    def test_key_region(self) -> None:
        BLACK_THRONE_LOCATIONS = get_location_list_from_json(self.world, "Black Throne.json")
        BROKEN_STAIRS_LOCATIONS = get_location_list_from_json(self.world, "Broken Stairs.json")
        HOLLOWS_LOCATIONS = get_location_list_from_json(self.world, "Hollows.json")
        IRON_CANOPY_LOCATIONS = get_location_list_from_json(self.world, "Iron Canopy.json")
        TWILIGHT_CATHEDRAL_LOCATIONS = get_location_list_from_json(self.world, "Twilight Cathedral.json")

        self.shuffled_item_regions("Black Throne Beholder Key", BLACK_THRONE_LOCATIONS, 2)
        self.shuffled_item_regions("Broken Stairs Beholder Key", BROKEN_STAIRS_LOCATIONS, 1)
        self.shuffled_item_regions("Hollows Beholder Key", HOLLOWS_LOCATIONS, 3)
        self.shuffled_item_regions("Iron Canopy Beholder Key", IRON_CANOPY_LOCATIONS, 2)
        self.shuffled_item_regions("Twilight Cathedral Beholder Key", TWILIGHT_CATHEDRAL_LOCATIONS, 2)

class TestKeysSanity(DSTestBase):
    options = {
        "keys": "keysanity"
        }

    def test_key_anywhere(self) -> None:
        self.shuffled_item("Black Throne Beholder Key", count = 2)
        self.shuffled_item("Broken Stairs Beholder Key", count = 1)
        self.shuffled_item("Hollows Beholder Key", count = 3)
        self.shuffled_item("Iron Canopy Beholder Key", count = 2)
        self.shuffled_item("Twilight Cathedral Beholder Key", count = 2)