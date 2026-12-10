from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.rules import CanReachRegion, Has, HasAll, HasAny, HasAnyCount, OptionFilter, Rule, False_, True_
from typing import Any

from .Options import ShuffleKeys, ShuffleHearts, ShuffleSword

if TYPE_CHECKING:
    from .World import DSWorld

HAS_ABYSSAL_CHAIN = Has("Abyssal Chain")
HAS_ANY_SWORD = HasAny("Armageddon Blade", "Chaoseater", "Progressive Sword")
HAS_BLOCK_COUNTER = Has("Block Counter")
HAS_CHAOS_FORM = Has("Chaos Form")
HAS_CHRONOMANCER = Has("Chronomancer")
HAS_CROSSBLADE = Has("Crossblade")
HAS_EARTHCALLER = Has("Earthcaller")
HAS_GAUNTLET = Has("Tremor Gauntlet")
HAS_MASK = Has("Mask of Shadows")
HAS_MERCY = Has("Mercy")
HAS_RUIN = Has("Ruin")
HAS_SERPENT_HOLES = Has("Serpent Holes")
HAS_SHADOWFLIGHT = Has("Shadowflight")
HAS_VOIDWALKER = Has("Voidwalker")
CAN_BEAT_ABADDON = HasAll("Mask of Shadows", "Ruin") & HasAnyCount({"Armageddon Blade" : 1, "Progressive Sword" : 2}, options = [OptionFilter(ShuffleSword, "vanilla", "ne")], filtered_resolution = True) & HasAll("Abyssal Chain", "Crossblade", "Shadowflight", "Tremor Gauntlet", options = [OptionFilter(ShuffleSword, "vanilla", "eq")], filtered_resolution = True)
CAN_BLOCK = True_()
CAN_BREAK_CHAINED_CUBES = HasAny("Armageddon Blade", "Chaoseater", "Progressive Sword", "Tremor Gauntlet", "Hellraiser", "Harvester", "Progressive Scythe")
CAN_CLIMB_DEMONIC_GROWTH = True_()
CAN_DETONATE_BOMBS = HasAny("Crossblade", "Mercy")
CAN_DOUBLE_JUMP = True_()
CAN_DRAG = True_()
CAN_FIGHT = HasAny("Armageddon Blade", "Chaoseater", "Progressive Sword", "Tremor Gauntlet", "Hellraiser", "Harvester", "Progressive Scythe")
CAN_GLIDE = CAN_DOUBLE_JUMP & HAS_SHADOWFLIGHT
CAN_GRAB = True_()
CAN_HIT_CRYSTAL_BLADES = HasAny("Crossblade", "Mercy")
CAN_HURT_GOREMAW = HasAny("Crossblade", "Mercy")
CAN_LEDGE_GRAB = True_()
CAN_SLOW_TIME_FROM_AFAR = HasAll("Crossblade", "Chronomancer")
CAN_SWIM = True_()
CAN_SOUL_BRIDGE = HasAll("Ruin", "Soul Bridge")
CAN_THROW = True_()

def set_entrance_rule(world: DSWorld, entrance_name: str, rule: Rule[Any]):
    world.set_rule(world.get_entrance(entrance_name), rule)

def set_entrance_key_rule(world: DSWorld, entrance_name: str, item_name: str, count: int, rule: Rule[Any] = True_()):
    world.set_rule(world.get_entrance(entrance_name), Has(item_name, count, options = [OptionFilter(ShuffleKeys, "region", "eq")], filtered_resolution = True) & Has(item_name, count, options = [OptionFilter(ShuffleKeys, "keysanity", "eq")], filtered_resolution = True) & rule)

def set_location_rule(world: DSWorld, location_name: str, rule: Rule[Any]):
    world.set_rule(world.get_location(location_name), rule)

def set_all_rules(world: DSWorld) -> None:

    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)

def set_all_entrance_rules(world: DSWorld) -> None:

    """Anvil Ford's Entrances"""

    anvil_ford_to_anvil_ford_challenge_area = world.get_entrance("Anvil's Ford to Anvil's Ford Challenge Area")
    world.set_rule(anvil_ford_to_anvil_ford_challenge_area, HAS_CHAOS_FORM | HAS_GAUNTLET)
    anvil_ford_challenge_area_to_hollows_access_tunnel = world.get_entrance("Anvil's Ford Challenge Area to Hollows Access Tunnel")
    world.set_rule(anvil_ford_challenge_area_to_hollows_access_tunnel, HAS_CROSSBLADE)

    """Ashlands Entrances"""

    ashlands_1_to_ashlands_2 = world.get_entrance("Ashlands Central Tower Area to West Tower Area")
    world.set_rule(ashlands_1_to_ashlands_2, CAN_SLOW_TIME_FROM_AFAR & CAN_GLIDE)
    ashlands_west_to_cave = world.get_entrance("Ashlands West Tower to Cave Area")
    world.set_rule(ashlands_west_to_cave, CAN_SLOW_TIME_FROM_AFAR)
    ashlands_cave_to_goremaw = world.get_entrance("Ashlands Cave Area to Goremaw Tunnel")
    world.set_rule(ashlands_cave_to_goremaw, HAS_CROSSBLADE | (HAS_CHRONOMANCER & HAS_GAUNTLET))
    ashlands_desert_to_central = world.get_entrance("Ashlands Ash Titan Desert to Central Tower Area")
    world.set_rule(ashlands_desert_to_central, HAS_RUIN)
    ashlands_desert_to_west = world.get_entrance("Ashlands Ash Titan Desert to West Tower Area")
    world.set_rule(ashlands_desert_to_west, HAS_RUIN)
    ashlands_desert_to_north_edge = world.get_entrance("Ashlands Ash Titan Desert to Northern Edge")
    world.set_rule(ashlands_desert_to_north_edge, HAS_RUIN)
    ashlands_desert_to_east = world.get_entrance("Ashlands Ash Titan Desert to East Island")
    world.set_rule(ashlands_desert_to_east, HAS_RUIN)
    ashlands_desert_to_cliff = world.get_entrance("Ashlands Ash Titan Desert to North East Cliff")
    world.set_rule(ashlands_desert_to_cliff, HAS_RUIN & CAN_GLIDE)
    ashlands_desert_to_west_cliff = world.get_entrance("Ashlands Ash Titan Desert to West Cliff")
    world.set_rule(ashlands_desert_to_west_cliff, HAS_ABYSSAL_CHAIN & HAS_MASK & HAS_RUIN)
    ashlands_cliff_to_top = world.get_entrance("Ashlands North East Cliff to Central Tower Top Floor")
    world.set_rule(ashlands_cliff_to_top, HAS_ABYSSAL_CHAIN)
    ashlands_west_to_iron_canopy = world.get_entrance("Ashlands to Iron Canopy")
    world.set_rule(ashlands_west_to_iron_canopy, CAN_SOUL_BRIDGE & HAS_ABYSSAL_CHAIN)
    ashlands_access_tunnel_1_to_2 = world.get_entrance("Ashlands Access Tunnel 1 to 2")
    world.set_rule(ashlands_access_tunnel_1_to_2, CAN_HURT_GOREMAW & CAN_GLIDE)
    ashlands_access_tunnel_to_desert = world.get_entrance("Ashlands Access Tunnel to Ashlands Desert")
    world.set_rule(ashlands_access_tunnel_to_desert, HAS_RUIN)
    ashlands_access_tunnel_to_ashlands = world.get_entrance("Ashlands Access Tunnel to Central Tower Area")
    world.set_rule(ashlands_access_tunnel_to_ashlands, CAN_SLOW_TIME_FROM_AFAR)

    """Black Throne Entrances"""
 
    black_throne_first_to_end = world.get_entrance("Black Throne East Path to End of First Room")
    world.set_rule(black_throne_first_to_end, HAS_CROSSBLADE)
    black_throne_bridge = world.get_entrance("Black Throne First Room across the Bridge")
    world.set_rule(black_throne_bridge, HAS_ABYSSAL_CHAIN & HAS_CROSSBLADE)
    black_throne_chained_cube_to_above = world.get_entrance("Black Throne East Guardian First Floor to Second")
    world.set_rule(black_throne_chained_cube_to_above, HAS_VOIDWALKER)
    black_throne_east_2_to_3 = world.get_entrance("Black Throne East Guardian Second Floor to Third")
    world.set_rule(black_throne_east_2_to_3, HAS_VOIDWALKER)
    black_throne_east_2_to_4 = world.get_entrance("Black Throne East Guardian Second Floor to Fourth")
    world.set_rule(black_throne_east_2_to_4, CAN_GLIDE)
    black_throne_4_to_5 = world.get_entrance("Black Throne East Guardian Fourth Floor to Fifth")
    world.set_rule(black_throne_4_to_5, HAS_VOIDWALKER)
    black_throne_central_to_north = world.get_entrance("Black Throne Central Hub to North Path")
    world.set_rule(black_throne_central_to_north, Has("East Beam") & HAS_CROSSBLADE & CAN_GLIDE & HAS_VOIDWALKER)
    black_throne_central_to_loop = world.get_entrance("Black Throne Central Hub to SW Loop")
    world.set_rule(black_throne_central_to_loop, HasAll("East Beam", "North Beam") & HAS_ABYSSAL_CHAIN & HAS_CROSSBLADE & CAN_GLIDE & HAS_VOIDWALKER)
    black_throne_across_last_bridge = world.get_entrance("Black Throne Last Path across the Bridge")
    world.set_rule(black_throne_across_last_bridge, HAS_ABYSSAL_CHAIN & CAN_GLIDE & HAS_VOIDWALKER)
    black_throne_central_to_boss = world.get_entrance("Black Throne Central Hub to Boss Room")
    world.set_rule(black_throne_central_to_boss, HasAll("East Beam", "North Beam", "Last Beam"))
    black_throne_north_to_guardian = world.get_entrance("Black Throne North Path to Guardian")
    world.set_rule(black_throne_north_to_guardian, Has("Black Throne Beholder Key", count = 1, options = [OptionFilter(ShuffleKeys, "region", "eq")], filtered_resolution = True) & Has("Black Throne Beholder Key", count = 1, options = [OptionFilter(ShuffleKeys, "keysanity", "eq")], filtered_resolution = True) & CAN_GLIDE & HAS_VOIDWALKER)
    black_throne_central_to_last = world.get_entrance("Black Throne SW Loop to Last Path")
    world.set_rule(black_throne_central_to_last, Has("Black Throne Beholder Key", count = 2, options = [OptionFilter(ShuffleKeys, "region", "eq")], filtered_resolution = True) & Has("Black Throne Beholder Key", count = 2, options = [OptionFilter(ShuffleKeys, "keysanity", "eq")], filtered_resolution = True) & HasAll("East Beam", "North Beam") & HAS_ABYSSAL_CHAIN & HAS_CROSSBLADE & CAN_GLIDE & HAS_VOIDWALKER)

    """Broken Stairs Entrances"""

    set_entrance_rule(world, "Broken Stairs Access Tunnel from Choking Grounds to Highway Tunnel", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Broken Stairs Access Tunnel Highway Tunnel to Choking Grounds", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Broken Stairs Access Tunnel Highway Tunnel to Gauntlet", CAN_GLIDE)
    set_entrance_rule(world, "Broken Stairs Access Tunnel Gauntlet to Highway Tunnel", CAN_FIGHT)
    set_entrance_rule(world, "Broken Stairs Access Tunnel Gauntlet Combat to Broken Stairs", CAN_FIGHT)
    set_entrance_rule(world, "Broken Stairs Access Tunnel Lower Level to Highway Tunnel", CAN_DOUBLE_JUMP | CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Broken Stairs Main Area to Subway Underwater Cave", CAN_SWIM)
    set_entrance_rule(world, "Broken Stairs Subway Underwater Cave to Main Area", CAN_SWIM)
    set_entrance_rule(world, "Broken Stairs Main Area to Highway", CAN_GLIDE)
    set_entrance_rule(world, "Broken Stairs Highway to Middle Highway Platforms", CAN_GLIDE)
    set_entrance_rule(world, "Broken Stairs Middle Highway Platforms to Highway", CAN_GLIDE)
    set_entrance_rule(world, "Broken Stairs Middle Highway Platforms to Rooftops", CAN_FIGHT & CAN_GLIDE)
    set_entrance_rule(world, "Broken Stairs Rooftops to Middle Highway Platforms", CAN_GLIDE)
    set_entrance_rule(world, "Broken Stairs Rooftops to East Building", CAN_GLIDE)
    set_entrance_rule(world, "Broken Stairs East Building to Rooftops", CAN_GLIDE)
    set_entrance_key_rule(world, "Broken Stairs East Building Top Floor to Rooftop", "Broken Stairs Beholder Key", 1)

    """Choking Grounds Entrances"""

    set_entrance_rule(world, "Choking Grounds Access Tunnel to Scalding Gallow", CAN_GLIDE)
    set_entrance_rule(world, "Choking Grounds to Broken Stairs", CAN_LEDGE_GRAB & HAS_EARTHCALLER)
    set_entrance_rule(world, "Choking Grounds Access Tunnel Lava River Bed to Lower Area", CAN_DOUBLE_JUMP)
    set_entrance_rule(world, "Choking Grounds Access Tunnel Lower Area to Demonic Growth", CAN_CLIMB_DEMONIC_GROWTH & CAN_GLIDE & CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Choking Grounds Access Tunnel Demonic Growth to Middle Area", CAN_CLIMB_DEMONIC_GROWTH & HAS_ANY_SWORD)
    set_entrance_rule(world, "Choking Grounds Access Tunnel Middle Area to Demonic Growth", CAN_CLIMB_DEMONIC_GROWTH & HAS_ANY_SWORD)
    set_entrance_rule(world, "Choking Grounds Access Tunnel Middle Area to Portal Chest Area", HAS_VOIDWALKER)
    set_entrance_rule(world, "Choking Grounds Access Tunnel Portal Chest Area to Middle Area", HAS_VOIDWALKER)
    set_entrance_rule(world, "Choking Grounds Access Tunnel Middle Area to Upper Area", CAN_GLIDE)
    set_entrance_rule(world, "Choking Grounds Access Tunnel Upper Area to Middle Area", CAN_GLIDE)
    set_entrance_rule(world, "Choking Grounds Access Tunnel Upper Area to Choking Grounds", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Choking Grounds to Under Sarcophagus", CAN_DRAG)
    set_entrance_rule(world, "Choking Grounds North Building Bottom Floor to Main Area", CAN_CLIMB_DEMONIC_GROWTH)
    set_entrance_rule(world, "Choking Grounds North Building Bottom Floor to 2nd Floor", CAN_GLIDE)
    set_entrance_rule(world, "Choking Grounds North Building 2nd Floor to 3rd Floor", HAS_CROSSBLADE)
    set_entrance_rule(world, "Choking Grounds North Building 3rd Floor to 4th Floor", HAS_ABYSSAL_CHAIN)
    set_entrance_rule(world, "Choking Grounds North Building 4th Floor to Top Floor", CAN_GLIDE & HAS_MASK)

    """Crossroads Entrances"""

    set_entrance_rule(world, "Crossroads to Library", HAS_EARTHCALLER)
    set_entrance_rule(world, "Crossroads South Crater to Main Area", CAN_CLIMB_DEMONIC_GROWTH)
    set_entrance_rule(world, "Crossroads Subway Station to Demonic Growth", CAN_CLIMB_DEMONIC_GROWTH & HAS_ANY_SWORD)
    set_entrance_rule(world, "Crossroads Demonic Growth to Subway Station", CAN_CLIMB_DEMONIC_GROWTH & HAS_ANY_SWORD)
    set_entrance_rule(world, "Crossroads Demonic Growth to Subway Station's End", CAN_CLIMB_DEMONIC_GROWTH & HAS_ANY_SWORD)
    set_entrance_rule(world, "Crossroads Subway Station's End to Demonic Growth", CAN_CLIMB_DEMONIC_GROWTH & HAS_ANY_SWORD)
    set_entrance_rule(world, "Crossroads Subway Station to Underground Lake", CAN_SWIM)
    set_entrance_rule(world, "Crossroads Underground Lake to Subway Station", CAN_CLIMB_DEMONIC_GROWTH)
    set_entrance_rule(world, "Crossroads Subway Station's End to Underground Lake", CAN_SWIM)
    set_entrance_rule(world, "Crossroads East Crater to Main Area", CAN_CLIMB_DEMONIC_GROWTH)
    set_entrance_rule(world, "Crossroads Main Area to Seraphim Hotel Canopy", HAS_ABYSSAL_CHAIN & HAS_MASK & CAN_GLIDE)

    """Drowned Pass Entrances"""

    set_entrance_rule(world, "Drowned Pass Access Tunnel to Big Fan", CAN_FIGHT)
    set_entrance_rule(world, "Drowned Pass Big Fan to Access Tunnel", CAN_DOUBLE_JUMP & CAN_FIGHT)
    set_entrance_rule(world, "Drowned Pass Access Tunnel Big Fan to Control Room", CAN_DOUBLE_JUMP)
    set_entrance_rule(world, "Drowned Pass Access Tunnel Control Room to Big Fan", CAN_DOUBLE_JUMP)
    set_entrance_rule(world, "Drowned Pass Access Tunnel Big Fan to Down and Over Passage", CAN_GLIDE & HAS_ABYSSAL_CHAIN & Has("Drowned Pass Access Tunnel Rotating Blades"))
    set_entrance_rule(world, "Drowned Pass Down and Over Passage to Under Portal", CAN_GLIDE & HAS_VOIDWALKER & Has("Drowned Pass Access Tunnel Portal Placed"))
    set_entrance_rule(world, "Drowned Pass Access Tunnel Big Fan to West Passage", Has("Drowned Pass Access Tunnel Rotating Blades"))
    set_entrance_rule(world, "Drowned Pass Access Tunnel West Passage to Big Fan", Has("Drowned Pass Access Tunnel Rotating Blades"))
    set_entrance_rule(world, "Drowned Pass Access Tunnel Under Portal to Access Tunnel", CAN_DOUBLE_JUMP & CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Drowned Pass to West Alcove", HAS_ABYSSAL_CHAIN)
    set_entrance_rule(world, "Drowned Pass West Alcove to Drowned Pass", HAS_ABYSSAL_CHAIN)
    set_entrance_rule(world, "Drowned Pass to Lake", CAN_SWIM)
    set_entrance_rule(world, "Drowned Pass Lake to NW Cavern", HAS_GAUNTLET)
    set_entrance_rule(world, "Drowned Pass West Alcove to Lake", CAN_SWIM)
    set_entrance_rule(world, "Drowned Pass Under Waterfall to Lake", CAN_SWIM)
    set_entrance_rule(world, "Drowned Pass NE Cavern to Lake", CAN_SWIM)
    set_entrance_rule(world, "Drowned Pass NW Cavern to Lake", CAN_SWIM & HAS_GAUNTLET)
    set_entrance_rule(world, "Drowned Pass Lake to Semi Submerged Buildings", CAN_DOUBLE_JUMP)
    set_entrance_rule(world, "Drowned Pass Semi Submerged Buildings to Lake", CAN_SWIM)
    set_entrance_rule(world, "Drowned Pass SE Cavern to Lake", CAN_SWIM)
    set_entrance_rule(world, "Drowned Pass South Beach to Lake", CAN_SWIM)
    set_entrance_rule(world, "Drowned Pass to Anvil's Ford Access Tunnel", HAS_EARTHCALLER)

    """Dry Road Entrances"""

    set_entrance_rule(world, "Dry Road Access Tunnel 1 to Scalding Gallow", HAS_GAUNTLET)
    dry_road_to_ashlands = world.get_entrance("Dry Road to Ashlands")
    world.set_rule(dry_road_to_ashlands, CAN_HURT_GOREMAW & CAN_GLIDE)
    #dry_road_to_vulgrim = world.get_entrance("Dry Road to Vulgrim's Shop")
    #world.set_rule(dry_road_to_vulgrim, CAN_GLIDE)
    dry_road_access_tunnel_1_to_2 = world.get_entrance("Dry Road Access Tunnel 1 to 2")
    world.set_rule(dry_road_access_tunnel_1_to_2, HAS_CHRONOMANCER & HAS_GAUNTLET)

    """Eden Entrances"""

    eden_to_tree = world.get_entrance("Eden to Tree of Knowledge")
    world.set_rule(eden_to_tree, HAS_MASK)

    """Hollows Entrances"""

    hollows_water_room_to_maintenance = world.get_entrance("Hollows Water Room to Maintenance Area")
    world.set_rule(hollows_water_room_to_maintenance, HAS_CROSSBLADE)
    hollows_1_to_hollows_5 = world.get_entrance("Hollows Clock Room to Train Wreck Area")
    world.set_rule(hollows_1_to_hollows_5, HAS_GAUNTLET & CAN_GLIDE)
    hollows_2_to_4 = world.get_entrance("Hollows Water Room to Machinery Room")
    world.set_rule(hollows_2_to_4, HAS_GAUNTLET)
    hollows_4_to_2 = world.get_entrance("Hollows Machinery Room to Water Room")
    world.set_rule(hollows_4_to_2, HAS_GAUNTLET & CAN_GLIDE)
    hollows_5_to_hollows_6 = world.get_entrance("Hollows Train Wreck Area to Locust Room")
    world.set_rule(hollows_5_to_hollows_6, HAS_CROSSBLADE)
    hollows_7_to_8 = world.get_entrance("Hollows Flooded Room to above Flooded Room")
    world.set_rule(hollows_7_to_8, CAN_GLIDE)
    hollows_9_to_hollows_10 = world.get_entrance("Hollows Griever Tunnel to Flooded Canyon")
    world.set_rule(hollows_9_to_hollows_10, HAS_GAUNTLET)
    hollows_3_to_hollows_4 = world.get_entrance("Hollows Chained Cube Area to Hollows Machinery Room")
    world.set_rule(hollows_3_to_hollows_4, Has("Hollows Beholder Key", count = 1, options = [OptionFilter(ShuffleKeys, "region", "eq")], filtered_resolution = True) & Has("Hollows Beholder Key", count = 1, options = [OptionFilter(ShuffleKeys, "keysanity", "eq")], filtered_resolution = True) & HAS_GAUNTLET)
    hollows_2_to_hollows_3 = world.get_entrance("Hollows Maintenance Area to Chained Cube Area")
    world.set_rule(hollows_2_to_hollows_3, Has("Hollows Beholder Key", count = 2, options = [OptionFilter(ShuffleKeys, "region", "eq")], filtered_resolution = True) & Has("Hollows Beholder Key", count = 2, options = [OptionFilter(ShuffleKeys, "keysanity", "eq")], filtered_resolution = True))
    hollows_5_to_hollows_9 = world.get_entrance("Hollows Train Wreck Area to Griever Tunnel")
    world.set_rule(hollows_5_to_hollows_9, Has("Hollows Beholder Key", count = 3, options = [OptionFilter(ShuffleKeys, "region", "eq")], filtered_resolution = True) & Has("Hollows Beholder Key", count = 3, options = [OptionFilter(ShuffleKeys, "keysanity", "eq")], filtered_resolution = True))

    """Iron Canopy Entrances"""

    iron_canopy_cocoon_to_past_spider = world.get_entrance("Iron Canopy Cocoon Area to Past the Spider Area")
    world.set_rule(iron_canopy_cocoon_to_past_spider, (CAN_SLOW_TIME_FROM_AFAR & HAS_GAUNTLET) | HAS_ABYSSAL_CHAIN)
    iron_canopy_cocoon_to_beneath_spider = world.get_entrance("Iron Canopy Cocoon Area to Broodmother Area")
    world.set_rule(iron_canopy_cocoon_to_beneath_spider, HAS_ABYSSAL_CHAIN)
    iron_canopy_cocoon_to_trench = world.get_entrance("Iron Canopy Cocoon Area to Infested Building")
    world.set_rule(iron_canopy_cocoon_to_trench, HAS_ABYSSAL_CHAIN)
    iron_canopy_webbed_floor_to_back_alley = world.get_entrance("Iron Canopy Webbed Floor Building to South Alley")
    world.set_rule(iron_canopy_webbed_floor_to_back_alley, CAN_HURT_GOREMAW & CAN_GLIDE)
    iron_canopy_south_alley_to_top_floors = world.get_entrance("Iron Canopy South Alley to Webbed Floor Building Top Floors")
    world.set_rule(iron_canopy_south_alley_to_top_floors, HAS_GAUNTLET)
    iron_canopy_top_floors_to_silitha = world.get_entrance("Iron Canopy Webbed Floor Building Top Floors to Silitha's Loom")
    world.set_rule(iron_canopy_top_floors_to_silitha, Has("Spider defeated", count = 5))
    iron_canopy_top_floors_to_chained_cube = world.get_entrance("Iron Canopy Webbed Floor Building Top Floors to Chained Cube Area")
    world.set_rule(iron_canopy_top_floors_to_chained_cube, HAS_ABYSSAL_CHAIN)
    iron_canopy_chained_cube_to_above = world.get_entrance("Iron Canopy Chained Cube Area to above")
    world.set_rule(iron_canopy_chained_cube_to_above, HAS_ABYSSAL_CHAIN)
    iron_canopy_broodmother_to_above = world.get_entrance("Iron Canopy Broodmother Area to above Chained Cube Area")
    world.set_rule(iron_canopy_broodmother_to_above, HAS_ABYSSAL_CHAIN & HAS_GAUNTLET & CAN_GLIDE)
    iron_canopy_trench_to_webbed_floor = world.get_entrance("Iron Canopy Infested Building to Webbed Floor Building")
    world.set_rule(iron_canopy_trench_to_webbed_floor, Has("Iron Canopy Beholder Key", count = 1, options = [OptionFilter(ShuffleKeys, "region", "eq")], filtered_resolution = True) & Has("Iron Canopy Beholder Key", count = 1, options = [OptionFilter(ShuffleKeys, "keysanity", "eq")], filtered_resolution = True))
    iron_canopy_above_to_top_floor = world.get_entrance("Iron Canopy above Chained Cube Area to Webbed Floor Building Top Floors")
    world.set_rule(iron_canopy_above_to_top_floor, Has("Iron Canopy Beholder Key", count = 2, options = [OptionFilter(ShuffleKeys, "region", "eq")], filtered_resolution = True) & Has("Iron Canopy Beholder Key", count = 2, options = [OptionFilter(ShuffleKeys, "keysanity", "eq")], filtered_resolution = True))
    iron_canopy_top_floor_to_above = world.get_entrance("Iron Canopy Webbed Floor Building Top Floors to above Chained Cube Area")
    world.set_rule(iron_canopy_top_floor_to_above, Has("Iron Canopy Beholder Key", count = 2, options = [OptionFilter(ShuffleKeys, "region", "eq")], filtered_resolution = True) & Has("Iron Canopy Beholder Key", count = 2, options = [OptionFilter(ShuffleKeys, "keysanity", "eq")], filtered_resolution = True))

    """Leviathan's Drift Entrances"""

    leviathan_drift_to_upper = world.get_entrance("Leviathan's Drift to Upper Area")
    world.set_rule(leviathan_drift_to_upper, HAS_MASK & CAN_GLIDE)
    #leviathan_drift_to_eden = world.get_entrance("Leviathan's Drift to Eden")
    #world.set_rule(leviathan_drift_to_eden, HAS_RUIN & HAS_MASK & CAN_GLIDE)

    """Library Entrances"""

    set_entrance_rule(world, "Library South of Collapsed Floor to Entrance", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Library South of Collapsed Floor to East Elevated Walkway", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Library Collapsed Floor to South of Collapsed Floor", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Library Collapsed Floor to North of Collapsed Floor", CAN_CLIMB_DEMONIC_GROWTH)
    set_entrance_rule(world, "Library Collapsed Floor to Submarine Cave", CAN_SWIM)
    set_entrance_rule(world, "Library Submarine Cave to Collapsed Floor", CAN_DOUBLE_JUMP & CAN_SWIM)
    set_entrance_rule(world, "Library East Elevated Walkway to West Elevated Walkway", CAN_GLIDE)
    set_entrance_rule(world, "Library West Elevated Walkway to East Elevated Walkway", CAN_GLIDE)
    set_entrance_rule(world, "Library East Elevated Walkway to North Elevated Walkway", HAS_ABYSSAL_CHAIN)
    set_entrance_rule(world, "Library North Elevated Walkway to East Elevated Walkway", HAS_ABYSSAL_CHAIN)

    """Scalding Gallow Entrances"""

    set_entrance_rule(world, "Scalding Gallow Main Area to 2nd Floor Near Library", CAN_DOUBLE_JUMP)
    set_entrance_rule(world, "Scalding Gallow Main Area to Up the Bombable Pillar", CAN_DETONATE_BOMBS)
    set_entrance_rule(world, "Scalding Gallow Main Area to Mini Boss", CAN_FIGHT)
    set_entrance_rule(world, "Scalding Gallow Mini Boss to Samael's Prison", CAN_DRAG)
    set_entrance_rule(world, "Scalding Gallow Main Area to East Platform", CAN_GLIDE)
    set_entrance_rule(world, "Scalding Gallow East Platform to Main Area", CAN_GLIDE)
    set_entrance_rule(world, "Scalding East Platform to Choking Grounds", CAN_GLIDE)
    set_entrance_rule(world, "Scalding Gallow Main Area to Above Vulgrim", CAN_CLIMB_DEMONIC_GROWTH)
    set_entrance_rule(world, "Scalding Gallow Main Area to Under Samael's Prison", CAN_GLIDE)
    set_entrance_rule(world, "Scalding Gallow Under Samael's Prison to Main Area", CAN_GLIDE)
    set_entrance_rule(world, "Scalding Gallow Main Area to Drowned Pass", HAS_CROSSBLADE)
    set_entrance_rule(world, "Scalding Gallow Main Area to Dry Road", HAS_GAUNTLET)
    set_entrance_rule(world, "Scalding Gallow Main Area to Black Throne", Has("Guardian defeated", count = 4, options = [OptionFilter(ShuffleHearts, "heartsanity", "ne")], filtered_resolution = True) & Has("Heart of the Chosen", count = 4, options = [OptionFilter(ShuffleHearts, "heartsanity", "eq")], filtered_resolution = True))

    """Twilight Cathedral Entrances"""

    set_entrance_rule(world, "Twilight Cathedral Exterior South Edge to Main Area", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral Exterior Main Area to North Edge", HAS_ABYSSAL_CHAIN)
    set_entrance_rule(world, "Twilight Cathedral Exterior North Edge to Main Area", HAS_ABYSSAL_CHAIN)
    set_entrance_rule(world, "Twilight Cathedral South Wing to Main Hub", CAN_FIGHT)
    set_entrance_key_rule(world, "Twilight Cathedral South Wing to Conscript Room", "Twilight Cathedral Beholder Key", 1, CAN_FIGHT)
    set_entrance_rule(world, "Twilight Cathedral South Wing to Southernmost Room", CAN_FIGHT)
    set_entrance_rule(world, "Twilight Cathedral Southernmost Room to South Wing", CAN_FIGHT)
    set_entrance_rule(world, "Twilight Cathedral Southernmost Room to Lava 1F", CAN_THROW)
    set_entrance_rule(world, "Twilight Cathedral Southernmost Lava Room 1F to 2F", CAN_DOUBLE_JUMP & CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral South Wing East Balcony to West Balcony", CAN_DETONATE_BOMBS & CAN_GLIDE & CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral South Wing to Tunnel", CAN_FIGHT & Has("Twilight Cathedral South Wing Drop Statue"))
    set_entrance_rule(world, "Twilight Cathedral Tunnel to South Wing", CAN_CLIMB_DEMONIC_GROWTH & CAN_FIGHT & Has("Twilight Cathedral South Wing Drop Statue"))
    set_entrance_rule(world, "Twilight Cathedral South Wing Tunnel to Middle Area", CAN_DOUBLE_JUMP & CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral South Wing Middle Area to Tunnel", CAN_CLIMB_DEMONIC_GROWTH & CAN_DOUBLE_JUMP & CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral South Wing Tunnel to 2B East Corridor", CAN_DOUBLE_JUMP & CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral Door to Conscript Room", CAN_DOUBLE_JUMP)
    set_entrance_rule(world, "Twilight Cathedral Conscript Room to Door", CAN_DOUBLE_JUMP)
    set_entrance_rule(world, "Twilight Cathedral Main Hub to North Wing", Has("Twilight Cathedral South Wing Crystal Blade"))
    set_entrance_rule(world, "Twilight Cathedral North Wing to West Half of Northernmost Room 1F", Has("Twilight Cathedral North Wing Crystal Blade"))
    set_entrance_rule(world, "Twilight Cathedral North Wing West Half of Northernmost Room 1F to 2F", CAN_GLIDE)
    set_entrance_rule(world, "Twilight Cathedral North Wing 2F NW Balcony to SW Balcony", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral North Wing to 2F East Balcony", CAN_DRAG & CAN_LEDGE_GRAB & Has("Twilight Cathedral North Wing Statue Drop"))
    set_entrance_rule(world, "Twilight Cathedral North Wing East Balcony to East Half of Northernmost Room 2F", CAN_HURT_GOREMAW)
    set_entrance_rule(world, "Twilight Cathedral North Wing East Half of Northernmost Room 1F to 2F", CAN_GLIDE)
    set_entrance_rule(world, "Twilight Cathedral Main Hub to Basement", Has("Twilight Cathedral Main Hub Drop Statue"))
    set_entrance_rule(world, "Twilight Cathedral Basement to Main Hub", CAN_CLIMB_DEMONIC_GROWTH & Has("Twilight Cathedral Main Hub Drop Statue"))
    set_entrance_rule(world, "Twilight Cathedral Chained Cube Area to Basement Hub", HAS_CROSSBLADE | HAS_MERCY & Has("Twilight Cathedral Cube Chained Area Gauntlet"))
    set_entrance_rule(world, "Twilight Cathedral Basement Hub East Part to South Part", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral Basement Hub South Part to West Part", Has("Twilight Cathedral Basement Hub Gates Opened"))
    set_entrance_rule(world, "Twilight Cathedral Basement Hub West Part to North Part", CAN_DOUBLE_JUMP & CAN_LEDGE_GRAB & HAS_CROSSBLADE & Has("Twilight Cathedral Basement Hub Gates Opened"))
    set_entrance_rule(world, "Twilight Cathedral Basement Hub North Part to East Part", CAN_DOUBLE_JUMP)
    set_entrance_rule(world, "Twilight Cathedral Three Blades to Basement Hub North Part", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral Three Blades to West Path", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral Three Blades to East Path", HasAll("Twilight Cathedral West Crystal Blade", "Twilight Cathedral North Crystal Blade"))
    set_entrance_key_rule(world, "Twilight Cathedral Basement Hub South Part to South Path", "Twilight Cathedral Beholder Key", 2)
    set_entrance_rule(world, "Twilight Cathedral Lower Cogs to Lower North Alcove", CAN_DOUBLE_JUMP & CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral Lower Cogs to Lower South Alcove", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral Lower South Alcove to Bridge Room", CAN_LEDGE_GRAB & CAN_CLIMB_DEMONIC_GROWTH)
    set_entrance_rule(world, "Twilight Cathedral Bridge Room to Higher North Alcove", Has("Twilight Cathedral Rotating Bridge"))
    set_entrance_rule(world, "Twilight Cathedral Bridge Room to Higher South Alcove", Has("Twilight Cathedral Rotating Bridge"))
    set_entrance_rule(world, "Twilight Cathedral Bridge Room Combat", HasAny("Twilight Cathedral Bridge Room North Switch Risen", "Twilight Cathedral Bridge Room South Switch Risen"))
    set_entrance_rule(world, "Twilight Cathedral Bridge Room to West Path Crystal Blade", Has("Twilight Cathedral Bridge Room Lava Flow Stopped"))
    set_entrance_rule(world, "Twilight Cathedral Three Blades to North Path", CAN_GLIDE)
    set_entrance_rule(world, "Twilight Cathedral North Blade Path Zip Line", CAN_DETONATE_BOMBS & CAN_DOUBLE_JUMP)
    set_entrance_rule(world, "Twilight Cathedral North Blade Platform Room to East Alcove", CAN_DOUBLE_JUMP & Has("Twilight Cathedral North Blade Bomb"))
    set_entrance_rule(world, "Twilight Cathedral North Blade East Alcove to Platform Room", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral North Blade Platform Room Second Zip Line", CAN_LEDGE_GRAB & Has("Twilight Cathedral North Blade East Switch"))
    set_entrance_rule(world, "Twilight Cathedral North Crystal Blade to Platform Room", CAN_LEDGE_GRAB & HAS_CROSSBLADE)
    set_entrance_rule(world, "Twilight Cathedral South Blade Northern to Western Platform", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral South Blade Western to Northern Platform", CAN_LEDGE_GRAB)
    set_entrance_rule(world, "Twilight Cathedral 2B South Blade West Room to 3B", Has("Twilight Cathedral 2B South Blade West Room Gauntlet"))
    set_entrance_rule(world, "Twilight Cathedral 3B South Blade West Room to South Alcove", HAS_CROSSBLADE & Has("Twilight Cathedral 3B South Blade West Room Bomb"))
    set_entrance_rule(world, "Twilight Cathedral 3B South Blade West Room South Alcove to North Alcove", CAN_DOUBLE_JUMP)
    set_entrance_rule(world, "Twilight Cathedral 3B South Blade West Room North Alcove to South Alcove", CAN_DOUBLE_JUMP)
    set_entrance_rule(world, "Twilight Cathedral 3B South Blade West Room to East Alcove", HAS_CROSSBLADE & Has("Twilight Cathedral 3B South Blade West Room Bomb"))
    set_entrance_rule(world, "Twilight Cathedral South Blade Western to Eastern Platform", CAN_DOUBLE_JUMP & CAN_LEDGE_GRAB & Has("Twilight Cathedral South Blade Cranks"))
    set_entrance_rule(world, "Twilight Cathedral South Blade Western Platform Combat", Has("Twilight Cathedral South Blade Cranks"))
    set_entrance_rule(world, "Twilight Cathedral South Wing 2B East Corridor to East Room", HAS_CROSSBLADE & Has("Twilight Cathedral South Blade Cranks"))
    set_entrance_rule(world, "Twilight Cathedral South Wing 2B East Room to East Corridor", Has("Twilight Cathedral South Wing 2B East Room Gauntlet"))
    set_entrance_rule(world, "Twilight Cathedral North Wing to Boss Room", HasAll("Twilight Cathedral West Crystal Blade", "Twilight Cathedral North Crystal Blade", "Twilight Cathedral South Crystal Blade"))

    """Vulgrim Entrances"""

    set_entrance_rule(world, "Vulgrim to Serpent Holes", HAS_SERPENT_HOLES)
    set_entrance_rule(world, "Serpent Holes to Ashlands", CAN_GLIDE)
    set_entrance_rule(world, "Serpent Holes to Dry Road to Dry Road", CAN_GLIDE)

    """Bosses Entrances"""

    set_entrance_rule(world, "Anvil's Ford Ulthane", HAS_CHAOS_FORM)
    set_entrance_rule(world, "Anvil's Ford Uriel", CAN_FIGHT)
    set_entrance_rule(world, "Anvil's Ford Wicked K", CAN_FIGHT & CanReachRegion("Hollows Clock Room"))
    set_entrance_rule(world, "Ashlands Abyssal Gadiator", CAN_FIGHT)
    set_entrance_rule(world, "Black Throne Guardian", CAN_FIGHT & HAS_VOIDWALKER)
    set_entrance_rule(world, "Black Throne Straga", CAN_FIGHT & HAS_VOIDWALKER)
    set_entrance_rule(world, "Choking Grounds Wicked K", CAN_FIGHT & CanReachRegion("Drowned Pass"))
    set_entrance_rule(world, "Drowned Pass Wicked K", CAN_FIGHT & CanReachRegion("Anvil's Ford"))
    if world.options.sword == "shards":
        set_entrance_rule(world, "Dry Road Uriel", CAN_FIGHT & Has("Armageddon Blade Shard", count = 1))
    set_entrance_rule(world, "Eden Shadow War", CAN_FIGHT & HAS_MASK)
    set_entrance_rule(world, "Hollows Griever", CAN_FIGHT & HAS_GAUNTLET)
    set_entrance_rule(world, "Iron Canopy Broodmother", CAN_FIGHT & HAS_ABYSSAL_CHAIN & HAS_GAUNTLET)
    set_entrance_rule(world, "Iron Canopy Silitha", CAN_FIGHT & HAS_ABYSSAL_CHAIN)
    set_entrance_rule(world, "Leviathan's Drift Abaddon The Destroyer", CAN_BEAT_ABADDON)
    set_entrance_rule(world, "Leviathan's Drift Stygian", HAS_MERCY & HAS_RUIN)
    set_entrance_rule(world, "Scalding Gallow Phantom General", CAN_FIGHT)
    set_entrance_rule(world, "Twilight Cathedral 2B South Blade West Room Jailer", CAN_FIGHT & HAS_CROSSBLADE)
    set_entrance_rule(world, "Twilight Cathedral Tiamat", CAN_FIGHT & HAS_CROSSBLADE)
    set_entrance_rule(world, "Twilight Cathedral Wicked K", CAN_FIGHT)

def set_all_location_rules(world: DSWorld) -> None:

    """Armor Locations"""

    if world.options.armor != "vanilla" :
        set_location_rule(world, "Black Throne SW Loop West Alcove Chest", HAS_ABYSSAL_CHAIN & HAS_VOIDWALKER)

    """Artifacts Locations"""

    if world.options.artifacts != "vanilla" :
        set_location_rule(world, "Ashlands West Tower under North Drill Artifact", CAN_SLOW_TIME_FROM_AFAR & HAS_ABYSSAL_CHAIN)
        set_location_rule(world, "Black Throne SW Loop Artifact", CAN_GLIDE & HAS_VOIDWALKER)
        set_location_rule(world, "Broken Stairs Artifact", CAN_GLIDE)
        set_location_rule(world, "Broken Stairs Artifact", CAN_GLIDE)
        set_location_rule(world, "Hollows Pipe Leading North Artifact", Has("Stalactite Fell"))
        set_location_rule(world, "Hollows Machinery Room South of Platforms Artifact", CAN_GLIDE)
        set_location_rule(world, "Iron Canopy Webbed Floor Building Top Floors Artifact", HAS_ABYSSAL_CHAIN)
        set_location_rule(world, "Twilight Cathedral South Wing Artifact", CAN_CLIMB_DEMONIC_GROWTH)
        set_location_rule(world, "Twilight Cathedral North Wing Artifact", CAN_GLIDE)
        
    if world.options.artifacts == "artisanity" :
        set_location_rule(world, "Trade All Soldier Artifacts", Has("Soldier Artifact", count = world.options.soldier_artifacts.value))
        set_location_rule(world, "Trade All Champion Artifacts", Has("Champion Artifact", count = world.options.champion_artifacts.value))
        set_location_rule(world, "Trade Overlord Artifact", Has("Overlord Artifact"))

    """Corrupted Anvils Locations"""
    
    if world.options.sword != "vanilla" :
        set_location_rule(world, "Ashlands Armageddon Blade Shard", HAS_ABYSSAL_CHAIN & HAS_MASK)
        set_location_rule(world, "Broken Stairs Armageddon Blade Shard", HAS_MASK)
        set_location_rule(world, "Choking Grounds Armageddon Blade Shard", HAS_MASK)
        set_location_rule(world, "Crossroads Armageddon Blade Shard", HAS_MASK)
        set_location_rule(world, "Drowned Pass Armageddon Blade Shard", HAS_ABYSSAL_CHAIN & HAS_MASK)
        set_location_rule(world, "Dry Road Armageddon Blade Shard", HAS_MASK)
        set_location_rule(world, "Leviathan's Drift Armageddon Blade Shard", HAS_MASK)

    if world.options.sword == "shards" :
        set_location_rule(world, "Anvil's Ford Reforge the Blade", HAS_GAUNTLET & Has("Armageddon Blade Shard", count = world.options.armageddon.value))

    """Dungeon Items Locations"""

    if world.options.dungeon_items != "vanilla" :
        set_location_rule(world, "Black Throne East Path above Entrance Chest", HAS_CROSSBLADE & HAS_VOIDWALKER)
        set_location_rule(world, "Black Throne North Guardian Alcove Blocked by Ice Chest", HAS_GAUNTLET)
        set_location_rule(world, "Hollows across the Flooded Hole Chest", HAS_GAUNTLET)
        set_location_rule(world, "Iron Canopy West Building Left Chest", HAS_ABYSSAL_CHAIN)

    """Heart of the Chosen Locations"""

    if world.options.hearts != "remove":
        set_location_rule(world, "Scalding Gallow Trade First Heart of the Chosen", Has("Guardian defeated", count = 1))
        set_location_rule(world, "Scalding Gallow Trade Second Heart of the Chosen", Has("Guardian defeated", count = 2))
        set_location_rule(world, "Scalding Gallow Trade Third Heart of the Chosen", Has("Guardian defeated", count = 3))
        set_location_rule(world, "Scalding Gallow Trade Fourth Heart of the Chosen", Has("Guardian defeated", count = 4))

    """Keys Locations"""

    if world.options.keys != "vanilla" :
        set_location_rule(world, "Black Throne SW Loop High above Chest", HAS_ABYSSAL_CHAIN & HAS_VOIDWALKER)
        set_location_rule(world, "Hollows Flooded Room Chest", Has("Stalactite Fell"))
        set_location_rule(world, "Iron Canopy Infested Building Top Floor Chest", CAN_SLOW_TIME_FROM_AFAR)
        set_location_rule(world, "Iron Canopy above Chained Cube Area First Chest beyond Goremaws", HAS_ABYSSAL_CHAIN & HAS_CHRONOMANCER & CAN_GLIDE)
        set_location_rule(world, "Twilight Cathedral Three Blades East Room East Chest", Has("Twilight Cathedral Three Blades East Room Gauntlet"))

    """Chest Locations"""

    """Anvil Ford's Locations"""

    anvil_ford_ulthane_outscored = world.get_location("Anvil's Ford Challenge Area Ulthane outscored")
    world.set_rule(anvil_ford_ulthane_outscored, CanReachRegion("Ulthane"))
    anvil_ford_chest_ice_entrance = world.get_location("Anvil's Ford Challenge Area Chest Blocked by Ice near Entrance")
    world.set_rule(anvil_ford_chest_ice_entrance, HAS_GAUNTLET)
    anvil_ford_west_chest = world.get_location("Anvil's Ford Challenge Area West Platform Chest")
    world.set_rule(anvil_ford_west_chest, HAS_ABYSSAL_CHAIN)
    anvil_ford_chest_ice_uriel = world.get_location("Anvil's Ford Challenge Area Chest Blocked by Ice near Uriel")
    world.set_rule(anvil_ford_chest_ice_uriel, HAS_GAUNTLET)
    anvil_ford_access_tunnel_chest_ice = world.get_location("Anvil's Ford Access Tunnel Chest Blocked by Ice")
    world.set_rule(anvil_ford_access_tunnel_chest_ice, HAS_GAUNTLET)

    """Ahslands Locations"""

    ashlands_chest_by_goremaw = world.get_location("Ashlands Access Tunnel Chest by Goremaw")
    world.set_rule(ashlands_chest_by_goremaw, CAN_HURT_GOREMAW & CAN_GLIDE)
    ashlands_chest_north_by_goremaw = world.get_location("Ashlands Access Tunnel Chest by Goremaw")
    world.set_rule(ashlands_chest_north_by_goremaw, HAS_ABYSSAL_CHAIN | CAN_GLIDE)
    ashlands_elevated_chest = world.get_location("Ashlands Goremaw Tunnel Elevated Platform Chest")
    world.set_rule(ashlands_elevated_chest, CAN_GLIDE)
    ashlands_east_chest = world.get_location("Ashlands Goremaw Tunnel East Chest")
    world.set_rule(ashlands_east_chest, HAS_ABYSSAL_CHAIN & CAN_GLIDE)
    ashlands_north_chest_blocked_by_ice = world.get_location("Ashlands North Chest Blocked by Ice")
    world.set_rule(ashlands_north_chest_blocked_by_ice, HAS_GAUNTLET & HAS_RUIN)
    ashlands_chest_blocked_by_ice = world.get_location("Ashlands Access Tunnel Chest Blocked by Ice")
    world.set_rule(ashlands_chest_blocked_by_ice, HAS_GAUNTLET)
    ashlands_chest_above_goremaws = world.get_location("Ashlands Access Tunnel Above Three Goremaws Chest")
    world.set_rule(ashlands_chest_above_goremaws, HAS_ABYSSAL_CHAIN)

    """Black Throne Locations"""

    black_throne_north_central = world.get_location("Black Throne North Path Central Platform Chest")
    world.set_rule(black_throne_north_central, Has("North Beam") & HAS_ABYSSAL_CHAIN)
    black_throne_north_alcove = world.get_location("Black Throne North Guardian Alcove Chest")
    world.set_rule(black_throne_north_alcove, HAS_VOIDWALKER)
    black_throne_north_high = world.get_location("Black Throne North Guardian Alcove Chest")
    world.set_rule(black_throne_north_high, CAN_GLIDE & HAS_VOIDWALKER)
    black_throne_last_guardian = world.get_location("Black Throne Last Beam")
    world.set_rule(black_throne_last_guardian, HAS_CHRONOMANCER & HAS_CROSSBLADE & HAS_VOIDWALKER)
    black_throne_west_gauntlet = world.get_location("Black Throne Last Path West Chest above Gauntlet")
    world.set_rule(black_throne_west_gauntlet, CAN_GLIDE & HAS_VOIDWALKER)
    black_throne_south_gauntlet = world.get_location("Black Throne Last Path South Chest above Gauntlet")
    world.set_rule(black_throne_south_gauntlet, CAN_GLIDE)

    """Choking Grounds Locations"""

    set_location_rule(world, "Choking Grounds Aerial Brawl Reward", HAS_MASK)
    set_location_rule(world, "Choking Grounds Speed Brawl Reward", HAS_MASK)
    set_location_rule(world, "Choking Grounds The Gory End Reward", HAS_MASK)
    set_location_rule(world, "Choking Grounds Venomous Reward", HAS_MASK)

    """Crossroads Locations"""

    set_location_rule(world, "Crossroads Chest Behind Crystall Wall", HAS_GAUNTLET)
    set_location_rule(world, "Crossroads Armageddon Anvil", HAS_MASK)

    """Drowned Pass Locations"""

    set_location_rule(world, "Drowned Pass World of Pain Reward", HAS_MASK)
    set_location_rule(world, "Drowned Pass Defender Reward", HAS_MASK)
    set_location_rule(world, "Drowned Pass Wrath of War Reward", HAS_MASK)
    set_location_rule(world, "Drowned Pass Counter Killer Reward", HAS_BLOCK_COUNTER & HAS_MASK)
    set_location_rule(world, "Drowned Pass Chest Blocked by Ice", HAS_GAUNTLET)
    set_location_rule(world, "Drowned Pass Crystal Switch Platform Chest", CAN_DOUBLE_JUMP & CAN_LEDGE_GRAB & HAS_ANY_SWORD)

    """Dry Road Locations"""
    
    dry_road_voidwalker_chest = world.get_location("Dry Road Access Tunnel above Gate Chest")
    world.set_rule(dry_road_voidwalker_chest, HAS_VOIDWALKER)

    """Eden Locations"""

    eden_spawn_chest = world.get_location("Eden Spawn Chest")
    world.set_rule(eden_spawn_chest, HAS_MASK)
    tree_behind_head = world.get_location("Tree of Knowledge behind Head Statue Chest")
    world.set_rule(tree_behind_head, HAS_MASK)
    tree_behind_head = world.get_location("Tree of Knowledge Eastmost Chest")
    world.set_rule(tree_behind_head, HAS_MASK)

    """Hollows Locations"""

    hollows_chest_under_goremaw = world.get_location("Hollows Chest under Goremaw")
    world.set_rule(hollows_chest_under_goremaw, CAN_HURT_GOREMAW)
    hollows_stalactite = world.get_location("Hollows Stalactite Fell")
    world.set_rule(hollows_stalactite, HAS_CROSSBLADE & HAS_GAUNTLET)

    """Iron Canopy Locations"""

    iron_canopy_left = world.get_location("Iron Canopy Cocoon Area South Platform Left Chest")
    world.set_rule(iron_canopy_left, HAS_ABYSSAL_CHAIN)
    iron_canopy_middle = world.get_location("Iron Canopy Cocoon Area South Platform Middle Chest")
    world.set_rule(iron_canopy_middle, HAS_ABYSSAL_CHAIN)
    iron_canopy_right = world.get_location("Iron Canopy Cocoon Area South Platform Right Chest")
    world.set_rule(iron_canopy_right, HAS_ABYSSAL_CHAIN)
    iron_canopy_roof_chest = world.get_location("Iron Canopy Past the Spider Area Up on the Roof Chest")
    world.set_rule(iron_canopy_roof_chest, HAS_ABYSSAL_CHAIN)
    iron_canopy_balcony = world.get_location("Iron Canopy Webbed Floor Building West Balcony Chest")
    world.set_rule(iron_canopy_balcony, CAN_HURT_GOREMAW)
    iron_canopy_south_middle = world.get_location("Iron Canopy West Building Middle Chest")
    world.set_rule(iron_canopy_south_middle, HAS_ABYSSAL_CHAIN)
    iron_canopy_south_right = world.get_location("Iron Canopy West Building Right Chest")
    world.set_rule(iron_canopy_south_right, HAS_ABYSSAL_CHAIN)
    iron_canopy_north_collapsible = world.get_location("Iron Canopy Chained Cube Area past Collapsible Floor Chest")
    world.set_rule(iron_canopy_north_collapsible, HAS_ABYSSAL_CHAIN)
    iron_canopy_chained_cube = world.get_location("Iron Canopy Chained Cube")
    world.set_rule(iron_canopy_chained_cube, CAN_BREAK_CHAINED_CUBES)
    iron_canopy_beyond_goremaw_2 = world.get_location("Iron Canopy above Chained Cube Area Second Chest beyond Goremaws")
    world.set_rule(iron_canopy_beyond_goremaw_2, HAS_ABYSSAL_CHAIN & HAS_CHRONOMANCER & CAN_GLIDE)
    iron_canopy_above_gauntlet = world.get_location("Iron Canopy Broodmother Area Above Gauntlet Chest")
    world.set_rule(iron_canopy_above_gauntlet, CAN_GLIDE)
    iron_canopy_cocoon_spider = world.get_location("Iron Canopy Cocoon Area Spider defeated")
    world.set_rule(iron_canopy_cocoon_spider, HAS_ABYSSAL_CHAIN)
    iron_canopy_webbed_floors_spider = world.get_location("Iron Canopy Webbed Floor Building Spider defeated")
    world.set_rule(iron_canopy_webbed_floors_spider, HAS_ABYSSAL_CHAIN)
    iron_canopy_top_floor_spider = world.get_location("Iron Canopy Top Floor Spider defeated")
    world.set_rule(iron_canopy_top_floor_spider, HAS_ABYSSAL_CHAIN)
    iron_canopy_chained_cube_spider = world.get_location("Iron Canopy Chained Cube Spider defeated")
    world.set_rule(iron_canopy_chained_cube_spider, HAS_ABYSSAL_CHAIN)
    iron_canopy_silitha_chest = world.get_location("Iron Canopy Silitha's Loom Chest before Boss Fight")
    world.set_rule(iron_canopy_silitha_chest, HAS_ABYSSAL_CHAIN)

    """Twilight Cathedral Locations"""

    set_location_rule(world, "Twilight Cathedral Exterior Chest Blocked by Ice", HAS_GAUNTLET)
    set_location_rule(world, "Twilight Cathedral Main Hub Drop Statue", CAN_HURT_GOREMAW | (Has("Twilight Cathedral Main Hub North Balcony Bomb") & CAN_THROW))
    set_location_rule(world, "Twilight Cathedral Southernmost Lava Room 2F Chest", CAN_LEDGE_GRAB | CAN_DOUBLE_JUMP)
    set_location_rule(world, "Twilight Cathedral South Wing Drop Statue", CAN_DRAG)
    set_location_rule(world, "Twilight Cathedral South Wing Crystal Blade", CAN_FIGHT)
    set_location_rule(world, "Twilight Cathedral North Wing Crystal Blade", CAN_HURT_GOREMAW | CAN_THROW)
    set_location_rule(world, "Twilight Cathedral North Wing Chest Under Crystal", CAN_THROW)
    set_location_rule(world, "Twilight Cathedral North Wing Statue Drop", CAN_DRAG)
    set_location_rule(world, "Twilight Cathedral Chained Cube", CAN_BREAK_CHAINED_CUBES)
    set_location_rule(world, "Twilight Cathedral Cube Chained Area Gauntlet", CAN_FIGHT & (HAS_ABYSSAL_CHAIN |HAS_CROSSBLADE | HAS_MERCY))
    set_location_rule(world, "Twilight Cathedral Basement Hub Clear Statue", CAN_DETONATE_BOMBS)
    set_location_rule(world, "Twilight Cathedral Basement Hub Statue Risen", Has("Twilight Cathedral Basement Hub Clear Statue"))
    set_location_rule(world, "Twilight Cathedral Basement Hub Gates Opened", HAS_CROSSBLADE)
    set_location_rule(world, "Twilight Cathedral Bridge Room Lower Bomb", CAN_THROW)
    set_location_rule(world, "Twilight Cathedral Bridge Room Cogs Crystal Bombed", HAS_CROSSBLADE & Has("Twilight Cathedral Bridge Room Lower Bomb"))
    set_location_rule(world, "Twilight Cathedral Bridge Room Rotating Bridge", Has("Twilight Cathedral Bridge Room Cogs Crystal Bombed"))
    set_location_rule(world, "Twilight Cathedral Bridge Room South Switch", CAN_THROW & (CAN_DETONATE_BOMBS | HAS_ABYSSAL_CHAIN))
    set_location_rule(world, "Twilight Cathedral Bridge Room Higher Bomb", CAN_THROW)
    set_location_rule(world, "Twilight Cathedral Bridge Room North Switch", HAS_CROSSBLADE & Has("Twilight Cathedral Bridge Room Higher Bomb"))
    set_location_rule(world, "Twilight Cathedral Bridge Room Lava Flow Stopped", HAS_CROSSBLADE & HasAll("Twilight Cathedral Bridge Room North Switch Risen", "Twilight Cathedral Bridge Room South Switch Risen"))
    set_location_rule(world, "Twilight Cathedral North Blade SE Switch", (CAN_LEDGE_GRAB | CAN_DOUBLE_JUMP) & HAS_CROSSBLADE & Has("Twilight Cathedral North Blade Crank"))
    set_location_rule(world, "Twilight Cathedral North Blade SW Switch", CAN_LEDGE_GRAB & CAN_DOUBLE_JUMP & HAS_CROSSBLADE & Has("Twilight Cathedral North Blade SE Switch"))
    set_location_rule(world, "Twilight Cathedral North Blade West Switch", CAN_LEDGE_GRAB & CAN_DOUBLE_JUMP & HAS_CROSSBLADE & Has("Twilight Cathedral North Blade SW Switch"))
    set_location_rule(world, "Twilight Cathedral North Blade Bomb", CAN_THROW & Has("Twilight Cathedral North Blade West Switch"))
    set_location_rule(world, "Twilight Cathedral North Blade East Switch", HAS_CROSSBLADE)
    set_location_rule(world, "Twilight Cathedral Three Blades East Room Gauntlet", CAN_FIGHT)
    set_location_rule(world, "Twilight Cathedral Three Blades East Room North Chest", Has("Twilight Cathedral Three Blades East Room Gauntlet"))
    set_location_rule(world, "Twilight Cathedral 2B South Blade West Room Gauntlet", CAN_FIGHT & HAS_CROSSBLADE)
    set_location_rule(world, "Twilight Cathedral 3B South Blade West Room Bomb", CAN_THROW)
    set_location_rule(world, "Twilight Cathedral 3B South Blade West Room North Alcove Crank", CAN_LEDGE_GRAB)
    set_location_rule(world, "Twilight Cathedral Secret Chest Light 8 Torches", HAS_CROSSBLADE & Has("Twilight Cathedral 3B South Blade West Room North Alcove Crank"))
    set_location_rule(world, "Twilight Cathedral 3B South Blade West Room East Alcove Crank", HAS_CROSSBLADE & Has("Twilight Cathedral 3B South Blade West Room Bomb"))
    set_location_rule(world, "Twilight Cathedral South Blade Cranks", Has("Twilight Cathedral 3B South Blade West Room East Alcove Crank"))
    set_location_rule(world, "Twilight Cathedral South Wing 2B East Room Gauntlet", CAN_FIGHT)

    """Vulgrim Locations"""

    set_location_rule(world, "Serpent Hole to Anvil's Ford Chest", HAS_ABYSSAL_CHAIN)
    set_location_rule(world, "Serpent Hole to Twilight Cathedral Chest", CAN_GLIDE & HAS_MASK)

    """Ennemies Locations"""

    set_location_rule(world, "Light Angel defeated", CAN_FIGHT)
    set_location_rule(world, "Light Angel executed", CAN_FIGHT)
    set_location_rule(world, "Angel Champion defeated", CAN_FIGHT)
    set_location_rule(world, "Angel Champion executed", CAN_FIGHT)
    set_location_rule(world, "Fallen Angel defeated", CAN_FIGHT)
    set_location_rule(world, "Fallen Angel executed", CAN_FIGHT)
    set_location_rule(world, "Ashworm defeated", CAN_FIGHT)
    set_location_rule(world, "Ashworm executed", CAN_FIGHT)
    set_location_rule(world, "Ashworm Baby defeated", CAN_FIGHT)
    set_location_rule(world, "Abyssal Rider defeated", CAN_FIGHT)
    set_location_rule(world, "Abyssal Rider executed", CAN_FIGHT)
    set_location_rule(world, "Broodling defeated", CAN_FIGHT)
    set_location_rule(world, "Broodling executed", CAN_FIGHT)
    set_location_rule(world, "Loom Warden defeated", CAN_FIGHT)
    set_location_rule(world, "Loom Warden executed", CAN_FIGHT)
    set_location_rule(world, "Caster defeated", CAN_FIGHT)
    set_location_rule(world, "Caster executed", CAN_FIGHT)
    set_location_rule(world, "Shadowcaster defeated", CAN_FIGHT)
    set_location_rule(world, "Shadowcaster executed", CAN_FIGHT)
    set_location_rule(world, "Duskwing defeated", CAN_FIGHT)
    set_location_rule(world, "Duskwing executed", CAN_FIGHT)
    set_location_rule(world, "Hellfire Duskwing defeated", CAN_FIGHT)
    set_location_rule(world, "Hellfire Duskwing executed", CAN_FIGHT)
    set_location_rule(world, "Fallen Duskwing defeated", CAN_FIGHT)
    set_location_rule(world, "Fallen Duskwing executed", CAN_FIGHT)
    set_location_rule(world, "Gholen defeated", CAN_FIGHT)
    set_location_rule(world, "Gholen executed", CAN_FIGHT)
    set_location_rule(world, "Earthcracker defeated", CAN_FIGHT)
    set_location_rule(world, "Earthcracker executed", CAN_FIGHT)
    set_location_rule(world, "Minion defeated", CAN_FIGHT)
    set_location_rule(world, "Minion executed", CAN_FIGHT)
    set_location_rule(world, "Minion Flamecaller defeated", CAN_FIGHT)
    set_location_rule(world, "Minion Flamecaller executed", CAN_FIGHT)
    set_location_rule(world, "Minion Goreclaw defeated", CAN_FIGHT)
    set_location_rule(world, "Minion Goreclaw executed", CAN_FIGHT)
    set_location_rule(world, "Phantom Guard defeated", CAN_FIGHT)
    set_location_rule(world, "Phantom Guard executed", CAN_FIGHT)
    set_location_rule(world, "Armored Phantom Guard defeated", CAN_FIGHT)
    set_location_rule(world, "Armored Phantom Guard executed", CAN_FIGHT)
    set_location_rule(world, "Trauma defeated", CAN_FIGHT)
    set_location_rule(world, "Trauma executed", CAN_FIGHT)
    set_location_rule(world, "Azure Grappleclaw defeated", CAN_FIGHT)
    set_location_rule(world, "Azure Grappleclaw executed", CAN_FIGHT)
    set_location_rule(world, "Rage Grappleclaw defeated", CAN_FIGHT)
    set_location_rule(world, "Rage Grappleclaw executed", CAN_FIGHT)
    set_location_rule(world, "Locust defeated", CAN_FIGHT)
    set_location_rule(world, "Locust executed", CAN_FIGHT)
    set_location_rule(world, "Stinger defeated", CAN_FIGHT)
    set_location_rule(world, "Stinger executed", CAN_FIGHT)
    set_location_rule(world, "Redtip defeated", CAN_FIGHT)
    set_location_rule(world, "Redtip executed", CAN_FIGHT)
    set_location_rule(world, "Undead defeated", CAN_FIGHT)
    set_location_rule(world, "Undead executed", CAN_FIGHT)
    set_location_rule(world, "Undead Lord defeated", CAN_FIGHT)
    set_location_rule(world, "Undead Lord executed", CAN_FIGHT)
    set_location_rule(world, "Crystal Conscript defeated", CAN_FIGHT)
    set_location_rule(world, "Crystal Conscript executed", CAN_FIGHT)
    set_location_rule(world, "Conscript defeated", CAN_FIGHT)
    set_location_rule(world, "Conscript executed", CAN_FIGHT)
    set_location_rule(world, "Wicked Male defeated", CAN_FIGHT)
    set_location_rule(world, "Wicked Male executed", CAN_FIGHT)
    set_location_rule(world, "Wicked Female defeated", CAN_FIGHT)
    set_location_rule(world, "Wicked Female executed", CAN_FIGHT)
    set_location_rule(world, "Fleshburster defeated", CAN_FIGHT)
    set_location_rule(world, "Ravenous defeated", CAN_FIGHT)
    set_location_rule(world, "Rot Mauler defeated", CAN_FIGHT)
    set_location_rule(world, "Rot Mauler executed", CAN_FIGHT)
    set_location_rule(world, "Wraith Scout defeated", CAN_FIGHT)
    set_location_rule(world, "Wraith Scout executed", CAN_FIGHT)
    set_location_rule(world, "Wraith Soldier defeated", CAN_FIGHT)
    set_location_rule(world, "Wraith Soldier executed", CAN_FIGHT)
    set_location_rule(world, "Crow defeated", CAN_FIGHT | CAN_THROW)
    set_location_rule(world, "Deep Lurker defeated", CAN_FIGHT)
    set_location_rule(world, "Phantom Champion defeated", CAN_FIGHT)
    set_location_rule(world, "Phantom Champion executed", CAN_FIGHT)
    set_location_rule(world, "Phantom Grenadier defeated", CAN_FIGHT)
    set_location_rule(world, "Phantom Grenadier executed", CAN_FIGHT)

def set_completion_condition(world: DSWorld) -> None:

    world.set_completion_rule(Has("Victory"))