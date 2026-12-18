from typing import Dict, List, Tuple, Any, Callable, TYPE_CHECKING
from BaseClasses import CollectionState
from worlds.generic.Rules import CollectionRule

if TYPE_CHECKING:
    from . import Blasphemous2World
else:
    Blasphemous2World = object


class Blas2Rules:
    player: int
    world: Blasphemous2World
    string_rules: Dict[str, Callable[[CollectionState], bool]]

    def __init__(self, world: "Blasphemous2World") -> None:
        self.player = world.player
        self.world = world
        self.multiworld = world.multiworld
        self.indirect_conditions: List[Tuple[str, str]] = []

        # BrandenEK/BlasII.Randomizer/Shuffle/BlasphemousInventory.cs
        self.string_rules = {
            # Prayers
            "galera": self.versegalera,
            "bmiracle": self.versemiracle,
            "liviana": self.verseliviana,
            "martinete": self.versemartinete,
            "rosa": self.verserosa,
            "zejel": self.versezejel,
            "serrana": self.verseserrana,
            "bcrown": self.versecrown,
            "penitent": self.versepenitent,
            "praviana": self.versepraviana,
            "cabal": self.versecabal,
            "rodena": self.verserodena,
            "bchalice": self.versechalice,

            "debla": self.chantdebla,
            "jabera": self.chantjabera,
            "mirabras": self.chantmirabras,
            "carcelera": self.chantcarcelera,
            "cante": self.chantcante,

            # Figures
            "goldfigures4": lambda state: self.goldfigures(state, 4),
            #"": self.figureliberated,

            # Quest Items
            "regulacloth": self.regulacloth,

            "elderscroll": self.elderscroll,
            "eldercloth": self.eldercloth,

            "letter1": self.letter1,
            "letter2": self.letter2,
            "letter3": self.letter3,
            "letter4": self.letter4,
            "letter5": self.letter5,

            "brokenkey": self.brokenkey,

            "tributes1": lambda state: self.tributes(state, 1),
            "tributes2": lambda state: self.tributes(state, 2),
            "tributes3": lambda state: self.tributes(state, 3),

            "kisses5": lambda state: self.kisses(state, 5),

            "rattle": self.rattle,

            "waxseeds6": lambda state: self.waxseeds(state, 6),

            "bosskeys5": lambda state: self.bosskeys(state, 5),

            "holyoil": self.holyoil,

            "mudkey": self.mudkey,
            "ceramickey": self.ceramickey,

            "lamp": self.lamp,

            "brokenring": self.brokenring,
            "completering": self.completering,

            "tools5": lambda state: self.tools(state, 5),

            "lullabies5": lambda state: self.lullabies(state, 5),

            "goldlumps10": lambda state: self.goldlumps(state, 10),
            "goldlumps20": lambda state: self.goldlumps(state, 20),

            # Weapons
            "censer": self.censer,
            "censerfx": self.censerfx,
            "rosary": self.rosary,
            "rosaryfx": self.rosaryfx,
            "rapier": self.rapier,
            "rapierfx": self.rapierfx,
            "meaculpa": self.meaculpa,
            "whip": self.whip,

            # Abilities
            "wallclimb": self.wallclimb,
            "doublejump": self.doublejump,
            "airdash": self.airdash,
            "ringclimb": self.ringclimb,
            "glasswalk": self.glasswalk,

            # Cherubs
            "cherubs10": lambda state: self.cherubs(state, 10),
            "cherubs17": lambda state: self.cherubs(state, 17),
            "cherubs24": lambda state: self.cherubs(state, 24),
            "cherubs29": lambda state: self.cherubs(state, 29),
            "cherubs33": lambda state: self.cherubs(state, 33),

            # Glitches
            #"hover": self.hover,
            #"mirabrasdive": self.mirabrasdive,

            # Tricks
            #"airignite": self.airignite,
            #"typhoon": self.typhoon,
            #"upslash": self.upslash,

            # Rooms
            "daughterrooms1": lambda state: self.daughter_rooms(state, 1),
            "daughterrooms2": lambda state: self.daughter_rooms(state, 2),
            "daughterrooms3": lambda state: self.daughter_rooms(state, 3),
            "daughterrooms4": lambda state: self.daughter_rooms(state, 4),
            "daughterrooms5": lambda state: self.daughter_rooms(state, 5),

            "shoprooms1": lambda state: self.shop_rooms(state, 1),
            "shoprooms2": lambda state: self.shop_rooms(state, 2),
            "shoprooms3": lambda state: self.shop_rooms(state, 3),
            "shoprooms4": lambda state: self.shop_rooms(state, 4),
            "shoprooms5": lambda state: self.shop_rooms(state, 5),
            "shoprooms6": lambda state: self.shop_rooms(state, 6),
            "shoprooms7": lambda state: self.shop_rooms(state, 7)
        }

    def load_rule(self, obj: Dict[str, Any]) -> Callable[[CollectionState], bool]:
        clauses = []
        for clause in obj["logic"]:
            reqs = []
            for req in clause["item_requirements"]:
                reqs.append(self.string_rules[req])
            if len(reqs) == 1:
                clauses.append(reqs[0])
            else:
                clauses.append(lambda state, reqs=reqs: all(req(state) for req in reqs))
        if not clauses:
            return lambda state: True
        elif len(clauses) == 1:
            return clauses[0]
        else:
            return lambda state: any(clause(state) for clause in clauses)


    # Prayers
    def versegalera(self, state: CollectionState) -> bool:
        return state.has("Galera of the Living Briar", self.player)

    def versemiracle(self, state: CollectionState) -> bool:
        return state.has("Bleeding Miracle", self.player)

    def verseliviana(self, state: CollectionState) -> bool:
        return state.has("Liviana of the Blighted Blades", self.player)

    def versemartinete(self, state: CollectionState) -> bool:
        return state.has("Martinete of Forge and Thunder", self.player)

    def verserosa(self, state: CollectionState) -> bool:
        return state.has("Rosa of the Three Stars", self.player)

    def versezejel(self, state: CollectionState) -> bool:
        return state.has("Zejel of the Cruelest Thorn", self.player)

    def verseserrana(self, state: CollectionState) -> bool:
        return state.has("Serrana of the Kindled Hearth", self.player)

    def versecrown(self, state: CollectionState) -> bool:
        return state.has("Bleeding Crown", self.player)

    def versepenitent(self, state: CollectionState) -> bool:
        return state.has("Prayer of the Penitent One", self.player)

    def versepraviana(self, state: CollectionState) -> bool:
        return state.has("Praviana of the Golden Dawn", self.player)

    def versecabal(self, state: CollectionState) -> bool:
        return state.has("Cabal of the Deep Wound", self.player)

    def verserodena(self, state: CollectionState) -> bool:
        return state.has("Rondeña to the Unyielding Pledge", self.player)

    def versechalice(self, state: CollectionState) -> bool:
        return state.has("Bleeding Chalice", self.player)

    def chantdebla(self, state: CollectionState) -> bool:
        return state.has("Debla of the Lights", self.player)

    def chantjabera(self, state: CollectionState) -> bool:
        return state.has("Jabera to the Poison of Jealousy", self.player)

    def chantmirabras(self, state: CollectionState) -> bool:
        return state.has("Mirabras of the Return to Port", self.player)

    def chantcarcelera(self, state: CollectionState) -> bool:
        return state.has("Carcelera of Bitter Blood", self.player)

    def chantcante(self, state: CollectionState) -> bool:
        return state.has("Cante Jondo of the Polluted Heart", self.player)

    # Figures
    def goldfigures(self, state: CollectionState, count: int) -> bool:
        return state.count_from_list_unique({"Cierzo", "Gregal", "Lebeche", "Jaloque"}, self.player) >= count

    # Quest Items
    def regulacloth(self, state: CollectionState) -> bool:
        return state.has("Regula's Cloth", self.player)


    def elderscroll(self, state: CollectionState) -> bool:
        return state.has("Scroll of the Elder", self.player)

    def eldercloth(self, state: CollectionState) -> bool:
        return state.has("Cloth of the Old Woman", self.player)


    def letter1(self, state: CollectionState) -> bool:
        return state.has("Cursed Letter, Page One", self.player)

    def letter2(self, state: CollectionState) -> bool:
        return state.has("Cursed Letter, Page Two", self.player)

    def letter3(self, state: CollectionState) -> bool:
        return state.has("Cursed Letter, Page Three", self.player)

    def letter4(self, state: CollectionState) -> bool:
        return state.has("Cursed Letter, Page Four", self.player)

    def letter5(self, state: CollectionState) -> bool:
        return state.has("Cursed Letter, Last Page", self.player)


    def brokenkey(self, state: CollectionState) -> bool:
        return state.has("Broken Key", self.player)


    def tributes(self, state: CollectionState, count: int) -> bool:
        return state.has("Forgotten Tribute", self.player, count)


    def kisses(self, state: CollectionState, count) -> bool:
        return state.has("Fervent Kiss", self.player, count)


    def rattle(self, state: CollectionState) -> bool:
        return state.has("Giant Rattle", self.player)


    def waxseeds(self, state: CollectionState, count: int) -> bool:
        return state.has("Wax Seed", self.player, count)


    def bosskeys(self, state: CollectionState, count: int) -> bool:
        return state.count_group_unique("bosskeys", self.player) >= count


    def holyoil(self, state: CollectionState) -> bool:
        return state.has("Holy Oil of Everlasting Anointment", self.player)


    def mudkey(self, state: CollectionState) -> bool:
        return state.has("Mud Key", self.player)
    
    def ceramickey(self, state: CollectionState) -> bool:
        return state.has("Ceramic Key", self.player)


    def lamp(self, state: CollectionState) -> bool:
        return state.has("Lamp of the Whisper of the Mist", self.player)


    def brokenring(self, state: CollectionState) -> bool:
        return state.has("Ring of the Perfidy", self.player)

    def completering(self, state: CollectionState) -> bool:
        return state.has("Ring of the Perfidy", self.player, 2)


    def tools(self, state: CollectionState, count: int) -> bool:
        return state.has("Sculptor's Tool", self.player, count)


    def lullabies(self, state: CollectionState, count: int) -> bool:
        return state.has("Piece of the Lullaby", self.player, count)


    def goldlumps(self, state: CollectionState, count: int) -> bool:
        return state.has("Lump of Gold", self.player, count)


    # Weapons
    def censer(self, state: CollectionState) -> bool:
        return True if self.world.options.starting_weapon == "veredicto" else state.has("Veredicto", self.player)

    def censerfx(self, state: CollectionState) -> bool:
        return self.censer(state) or self.whip(state) or self.meaculpa(state) and state.has("The Liberated", self.player)

    def rosary(self, state: CollectionState) -> bool:
        return True if self.world.options.starting_weapon == "ruego_al_alba" else state.has("Ruego Al Alba", self.player)

    def rosaryfx(self, state: CollectionState) -> bool:
        return True if self.world.options.starting_weapon == "ruego_al_alba" or self.world.options.starting_weapon == "mea_culpa" else state.has_any({"Ruego Al Alba", "Mea Culpa"}, self.player)

    def rapier(self, state: CollectionState) -> bool:
        return True if self.world.options.starting_weapon == "sarmiento_and_centella" else state.has("Sarmiento & Centella", self.player)

    def rapierfx(self, state: CollectionState) -> bool:
        return self.rapier(state) or self.meaculpa(state) and state.has("The Liberated", self.player)

    def meaculpa(self, state: CollectionState) -> bool:
        return True if self.world.options.starting_weapon == "mea_culpa" else state.has("Mea Culpa", self.player)

    def whip(self, state: CollectionState) -> bool:
        return True if self.world.options.starting_weapon == "embrujo" else state.has("Embrujo", self.player)


    # Abilities
    def wallclimb(self, state: CollectionState) -> bool:
        return state.has("Ivy of Ascension", self.player)

    def doublejump(self, state: CollectionState) -> bool:
        return state.has("Passage of Ash", self.player)

    def airdash(self, state: CollectionState) -> bool:
        return state.has("Mercy of the Wind", self.player)

    def ringclimb(self, state: CollectionState) -> bool:
        return state.has("Scions' Protection", self.player)

    def glasswalk(self, state: CollectionState) -> bool:
        return state.has("Broken Step", self.player)


    # Cherubs
    def cherubs(self, state: CollectionState, count) -> bool:
        return state.has("Cherub", self.player, count)


    # Rooms
    def daughter_rooms(self, state: CollectionState, count: int) -> bool:
        rooms: int = 0

        if self.wallclimb(state) and self.doublejump(state):
            rooms += 1
        if self.wallclimb(state) and self.doublejump(state) and self.censer(state) and self.rosary(state) and self.rapier(state):
            rooms += 1
        if self.wallclimb(state) and self.doublejump(state) and self.airdash(state) and self.rosary(state):
            rooms += 1
        if self.doublejump(state) and self.airdash(state) and self.ringclimb(state):
            rooms += 1
        if self.wallclimb(state) and self.doublejump(state) and self.airdash(state) and self.ringclimb(state) and self.censer(state) and self.rosary(state) and self.rapier(state):
            rooms += 1
        
        return rooms >= count
    
    def shop_rooms(self, state: CollectionState, count: int) -> bool:
        if not self.wallclimb(state):
            return 0 >= count
        if not self.rosary(state):
            return 1 >= count
        if not self.doublejump(state) or not self.censer(state):
            return 2 >= count
        if not self.airdash(state):
            return 4 >= count
        if not self.ringclimb(state) or not self.rapier(state):
            return 5 >= count
        if not self.bosskeys(state, 5):
            return 6 >= count
        return 7 >= count