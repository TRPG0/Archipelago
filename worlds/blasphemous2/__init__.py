import json
from typing import Dict, Any
from BaseClasses import Tutorial, Item, Location, Region, ItemClassification
from worlds.AutoWorld import World, WebWorld
from .Items import item_list, filler_list, locked_items, group_table, Blas2Mark
from .Locations import location_names, location_descriptions
from .LocationFlags import location_flags
from .Rules import Blas2Rules
from worlds.generic.Rules import set_rule
from .Options import Blasphemous2Options, blas2_option_presets
from .region_structure import regions as extracted_regions
from .region_structure import locations as extracted_locations


class Blasphemous2Web(WebWorld):
    theme = "stone"
    tutorials = [Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up the Blasphemous 2 Randomizer and connecting to an Archipelago Multiworld",
        "English",
        "setup_en.md",
        "setup/en",
        ["TRPG"]
    )]
    #location_descriptions = location_descriptions
    options_presets = blas2_option_presets


class Blasphemous2World(World):
    """
    The Penitent One awakens as Blasphemous 2 joins him once again in an endless struggle against The Miracle. Dive into a perilous new world filled with mysteries and secrets to discover, and tear your way through monstrous foes that stand between you and your quest to end the cycle once and for all.
    """

    game = "Blasphemous 2"
    web = Blasphemous2Web()

    item_name_to_id = {item.name: index+1 for index, item in enumerate(item_list)}
    location_name_to_id = {location: index+1 for index, location in enumerate(location_names.values())}

    item_name_groups = group_table

    options_dataclass = Blasphemous2Options
    options: Blasphemous2Options


    def create_item(self, name: str) -> "Blasphemous2Item":
        classification = ItemClassification.filler
        for i in item_list:
            if i.name == name:
                classification = i.classification

        return Blasphemous2Item(name, classification, self.item_name_to_id[name], self.player)


    def create_event(self, event: str):
        return Blasphemous2Item(event, ItemClassification.progression_skip_balancing, None, self.player)
    

    def get_filler_item_name(self) -> str:
        return self.random.choice(filler_list)
    

    def generate_early(self):
        #if self.options.exclude_long_quests:
        #    for location in location_flags["L"]:
        #        self.options.exclude_locations.value.add(location_names[location])

        #if self.options.exclude_shops:
        #    for location in location_flags["S"]:
        #        self.options.exclude_locations.value.add(location_names[location])
        pass


    def create_items(self):
        pool = []

        for item in item_list:
            count: int = item.count

            if (item.name == "Ruego Al Alba" and self.options.starting_weapon == "ruego_al_alba")\
            or (item.name == "Veredicto" and self.options.starting_weapon == "veredicto")\
            or (item.name == "Sarmiento & Centella" and self.options.starting_weapon == "sarmiento_and_centella")\
            or (item.name == "Mea Culpa" and self.options.starting_weapon == "mea_culpa"):
                count -= 1

            if not self.options.add_penitence_rewards:
                if item.name in group_table["penitence"]:
                    count = 0
                elif item.name == "Tears of Atonement (800)":
                    count += 5
            else:
                if item.name == "Tears of Atonement (800)":
                    count -= 1
            
            if item.name == "Cherub" and not self.options.shuffle_cherubs:
                count = 0

            if isinstance(item, Blas2Mark) and self.options.martyrdom_xp == "from_items":
                count = item.alt_count

            if count <= 0:
                continue
            else:
                for _ in range(count):
                    pool.append(self.create_item(item.name))

        self.multiworld.itempool += pool


    def create_regions(self):
        multiworld = self.multiworld
        player = self.player

        for r in extracted_regions:
            multiworld.regions.append(Region(r["name"], player, multiworld))

        blas2_logic = Blas2Rules(self)

        for r in extracted_regions:
            region = self.get_region(r["name"])

            for l in r["locations"]:
                region.add_locations({location_names[l]: self.location_name_to_id[location_names[l]]}, Blasphemous2Location)

        for l in extracted_locations:
            location = self.get_location(location_names[l["name"]])

            if not self.options.shuffle_cherubs and l["name"] in location_flags["C"]:
                location.place_locked_item(self.create_item("Cherub"))
            elif l["name"] in locked_items.keys():
                location.place_locked_item(self.create_item(locked_items[l["name"]]))

            set_rule(location, blas2_logic.load_rule(l))

            if l["name"] == "Z1808.r6":
                if self.options.ending == "ending_a":
                    multiworld.completion_condition[self.player] = lambda state: blas2_logic.load_rule(l) and state.has_all({"Cierzo", "Gregal", "Lebeche", "Jaloque"}, self.player)
                elif self.options.ending == "ending_c":
                    multiworld.completion_condition[self.player] = lambda state: blas2_logic.load_rule(l) and state.has_all({"Cierzo", "Gregal", "Lebeche", "Jaloque", "Mea Culpa", "Prayer of the Penitent One"}, self.player)
                else:
                    multiworld.completion_condition[self.player] = blas2_logic.load_rule(l)

        self.get_location(location_names["Z2904.i0"]).place_locked_item(self.create_item("Ring of the Perfidy"))


    def fill_slot_data(self) -> Dict[str, Any]:
        settings = {
            "LogicType": self.options.logic_type.value,
            "RequiredKeys": self.options.required_keys.value,
            "StartingWeapon": self.options.starting_weapon.value,
            "ShopMultiplier": self.options.shop_multiplier.value,
            "MartyrdomExperience": self.options.martyrdom_xp.value,
            "AddPenitenceRewards": self.options.add_penitence_rewards.value,
            "ShuffleCherubs": self.options.shuffle_cherubs.value,
            "DeathLink": self.options.death_link.value,
            #"ShuffleLongQuests": bool(not self.options.exclude_long_quests.value),
            #"ShuffleShops": bool(not self.options.exclude_shops.value),
        }

        slot_data = {
            "worldVersion": self.world_version.as_simple_string(),
            "settings": settings,
            "ending": self.options.ending.value
        }

        #self.export_item_location_maps()

        return slot_data
    

    def export_item_location_maps(self) -> None:
        with open("itemids.json", "w") as file_items:
            file_items.write(json.dumps([{"i": item.string_id, "s": index+1} for index, item in enumerate(item_list)], indent=4))

        with open("locationids.json", "w") as file_locations:
            file_locations.write(json.dumps([{"i": location, "s": index+1} for index, location in enumerate(location_names)], indent=4))


class Blasphemous2Item(Item):
    game: str = "Blasphemous 2"


class Blasphemous2Location(Location):
    game: str = "Blasphemous 2"
