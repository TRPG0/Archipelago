from typing import List, Dict, Set
from dataclasses import dataclass
from BaseClasses import ItemClassification as IC


@dataclass
class Blas2Item:
    name: str
    classification: IC
    string_id: str
    count: int = 1


@dataclass
class Blas2Mark(Blas2Item):
    alt_count: int = 1


item_list: List[Blas2Item] = [
    # Rosary Beads
    Blas2Item("Vitrified Lightning Bolt", IC.filler, "RB01"),
    Blas2Item("Earring of Regret", IC.filler, "RB02"),
    Blas2Item("Sphere Kissed by the Storm", IC.filler, "RB03"),
    Blas2Item("Lips of the Golden Mask", IC.filler, "RB04"),
    Blas2Item("Scorched Lily", IC.filler, "RB05"),
    Blas2Item("Imprint of Scalopendra", IC.filler, "RB06"),
    Blas2Item("Perforated Liar's Tongue", IC.filler, "RB07"),
    Blas2Item("Ill-fated Cord", IC.filler, "RB08"),
    Blas2Item("Compass of the Stranded", IC.filler, "RB09"),
    Blas2Item("Broken Bell", IC.filler, "RB10"),
    Blas2Item("Bead of Whimsical Essence", IC.filler, "RB11"),
    Blas2Item("Scratched Face from the Canvas", IC.filler, "RB12"),
    Blas2Item("Votive Offering of the Miserable", IC.filler, "RB13"),
    Blas2Item("Votive Offering of a Hopeful Mother", IC.filler, "RB14"),
    Blas2Item("Votive Offering Claimed by Rust", IC.filler, "RB15"),
    Blas2Item("Scratched Lead Sphere", IC.filler, "RB16"),
    Blas2Item("Salt-covered Spear Point", IC.filler, "RB17"),
    Blas2Item("Pewter Tears", IC.filler, "RB18"),
    Blas2Item("Price of Blood", IC.filler, "RB19"),
    Blas2Item("Obolus of Proximo", IC.filler, "RB20"),
    Blas2Item("Deformed Rat Skull", IC.filler, "RB21"),
    Blas2Item("Embossed Rat Skull", IC.filler, "RB22"),
    Blas2Item("Imperfect Sphere of Guilt", IC.filler, "RB23"),
    Blas2Item("Concentrated Sphere of Guilt", IC.filler, "RB24"),
    Blas2Item("Senior Embroiderer's Thimble", IC.filler, "RB25"),
    Blas2Item("Miniature Pincushion", IC.filler, "RB26"),
    Blas2Item("Chisel-Engraved Wounds", IC.filler, "RB27"),

    # Rosary Beads (Mea Culpa)
    Blas2Item("Raven Amulet", IC.filler, "RB101"),
    Blas2Item("Blood-stained Chain Link", IC.filler, "RB102"),
    Blas2Item("Traitor's Gaze", IC.filler, "RB103"),
    Blas2Item("Pearl of the Punished", IC.filler, "RB104"),
    Blas2Item("Bandage of the Heretic", IC.filler, "RB105"),
    Blas2Item("Antique Locket", IC.filler, "RB106"),

    # Prayers
    Blas2Item("Galera of the Living Briar", IC.progression, "PR01"),
    Blas2Item("Debla of the Lights", IC.progression, "PR02"),
    Blas2Item("Chime of the Twisted One", IC.useful, "PR03"),
    Blas2Item("Bleeding Miracle", IC.progression, "PR04"),
    Blas2Item("Taranto to my Sister", IC.useful, "PR05"),
    Blas2Item("Aubade to the Sleepless Iron", IC.useful, "PR06"),
    Blas2Item("Liviana of the Blighted Blades", IC.progression, "PR07"),
    Blas2Item("Martinete of Forge and Thunder", IC.progression, "PR08"),
    Blas2Item("Rosa of the Three Stars", IC.progression, "PR09"),
    Blas2Item("Zejel of the Cruelest Thorn", IC.progression, "PR10"),
    Blas2Item("Serrana of the Kindled Hearth", IC.progression, "PR11"),
    Blas2Item("Bleeding Crown", IC.progression, "PR12"),
    Blas2Item("Jabera to the Poison of Jealousy", IC.progression, "PR14"),
    Blas2Item("Seguiriya to the Memory of your Eyes", IC.useful, "PR15"),
    Blas2Item("Tiento to your Thorned Hairs", IC.useful, "PR16"),
    Blas2Item("Mirabras of the Return to Port", IC.progression, "PR17"),
    Blas2Item("Peteneras to the Burial of the Lights", IC.useful, "PR18"),

    # Prayers (Mea Culpa)
    Blas2Item("Prayer of the Penitent One", IC.progression, "PR101", 0),
    Blas2Item("Carcelera of Tender Relief", IC.progression, "PR102"),
    Blas2Item("Soleá of Excommunication", IC.useful, "PR103"),
    Blas2Item("Cante Jondo of the Polluted Heart", IC.progression, "PR104"),
    Blas2Item("Praviana of the Golden Dawn", IC.progression, "PR105"),
    Blas2Item("Cabal of the Deep Wound", IC.progression, "PR106"),
    Blas2Item("Rondeña to the Unyielding Pledge", IC.progression, "PR107"),
    Blas2Item("Bleeding Chalice", IC.progression, "PR108"),
    Blas2Item("Temple of the Three Winds", IC.useful, "PR109"),

    # Prayers (The Third Sin)
    Blas2Item("Carcelera of Bitter Blood", IC.progression, "PR201"),
    Blas2Item("Garrotín of the Forgotten Ones", IC.useful, "PR202"),
    Blas2Item("Vidalita of the Blind Eyes", IC.useful, "PR203"),
    Blas2Item("Jaleo of the Injured Dawn", IC.useful, "PR204"),

    # Figurines
    Blas2Item("The Anointed One", IC.filler, "FG01"),
    Blas2Item("The Veteran One", IC.filler, "FG02"),
    Blas2Item("The Punished One", IC.filler, "FG03"),
    Blas2Item("The Purified One", IC.filler, "FG04"),
    Blas2Item("The Tempest", IC.filler, "FG05"),
    Blas2Item("The Alchemist", IC.filler, "FG06"),
    Blas2Item("The Guide", IC.filler, "FG07"),
    Blas2Item("The Choirmaster", IC.filler, "FG08"),
    Blas2Item("The Woman of the Stolen Face", IC.filler, "FG09", 0),
    Blas2Item("The Selfless Father", IC.filler, "FG10", 0),
    Blas2Item("The Thurifer", IC.filler, "FG11"),
    Blas2Item("The Demented One", IC.filler, "FG12"),
    Blas2Item("The Pilgrim", IC.filler, "FG13"),
    Blas2Item("The Pillager", IC.filler, "FG14"),
    Blas2Item("The Partisan", IC.filler, "FG15"),
    Blas2Item("The Ecstatic Novice", IC.filler, "FG16"),
    Blas2Item("Viridiana", IC.filler, "FG17"),
    Blas2Item("The Flagellant", IC.filler, "FG18"),
    Blas2Item("The Confessor", IC.filler, "FG19", 0),
    Blas2Item("Castula", IC.filler, "FG20", 0),
    Blas2Item("Nacimiento", IC.filler, "FG21"),
    Blas2Item("The Scribe", IC.filler, "FG22"),
    Blas2Item("Trifon", IC.filler, "FG23", 0),
    Blas2Item("The Traitor", IC.filler, "FG25"),
    Blas2Item("The Bishop", IC.filler, "FG26"),
    Blas2Item("Tirso", IC.filler, "FG27"),
    Blas2Item("The Thirst", IC.filler, "FG28"),
    Blas2Item("Proximo", IC.filler, "FG29", 0),
    Blas2Item("Cierzo", IC.progression, "FG30"),
    Blas2Item("Gregal", IC.progression, "FG31"),
    Blas2Item("Lebeche", IC.progression, "FG32"),
    Blas2Item("Jaloque", IC.progression, "FG33"),
    Blas2Item("The Unwavering One", IC.filler, "FG36"),
    Blas2Item("Crisanta", IC.filler, "FG44", 0),
    Blas2Item("Cobijada Mayor", IC.filler, "FG45"),

    # Figurines (Mea Culpa)
    Blas2Item("The Oblivion", IC.filler, "FG101"),
    Blas2Item("The Mercy", IC.filler, "FG102"),
    Blas2Item("The Sisters", IC.filler, "FG103"),
    Blas2Item("The Beatified", IC.filler, "FG104"), 
    Blas2Item("The Mournful", IC.filler, "FG105"),
    Blas2Item("The Executed", IC.filler, "FG106"),
    Blas2Item("The Family", IC.filler, "FG107"),
    Blas2Item("The Prisoner", IC.filler, "FG108"),
    Blas2Item("The Dance", IC.filler, "FG109"),
    Blas2Item("The Thief", IC.filler, "FG110"),
    Blas2Item("The Crying", IC.filler, "FG111"),
    Blas2Item("The Liberated", IC.progression, "FG112"),
    Blas2Item("The Aide", IC.filler, "FG113"),

    # Figurines (The Third Sin)
    Blas2Item("Eliseo", IC.filler, "FG201"),
    Blas2Item("The Ascension", IC.filler, "FG202"),
    Blas2Item("The Judicious One", IC.filler, "FG203"),
    Blas2Item("Crescencia", IC.filler, "FG204"),
    Blas2Item("The Perfidy", IC.filler, "FG205"),
    Blas2Item("The Grief", IC.filler, "FG206"),
    Blas2Item("Cartography of the Bones", IC.filler, "FG207"),
    Blas2Item("Inner Voice", IC.filler, "FG208"),
    Blas2Item("Lady of the Mist", IC.filler, "FG209"),

    # Quest Items
    Blas2Item("Tears of Sap", IC.progression, "QI01", 0),
    Blas2Item("Immaculate Mother-of-Pearl Gouge", IC.progression, "QI02", 0),
    Blas2Item("Oils of the Blessed Mixture", IC.progression, "QI03", 0),
    Blas2Item("Remembrance of the Confessor", IC.filler, "QI04"),
    Blas2Item("Regula's Cloth", IC.progression, "QI05"),
    Blas2Item("Remembrance of Regula", IC.filler, "QI06"),
    Blas2Item("Scroll of the Elder", IC.progression, "QI07"),
    Blas2Item("Cloth of the Old Woman", IC.progression, "QI08"),
    Blas2Item("Remembrace of Trifon", IC.filler, "QI09"),
    Blas2Item("Remembrace of Castula", IC.filler, "QI10"),
    Blas2Item("Silver Shell File", IC.progression, "QI11", 0),
    Blas2Item("Sculptor's Resonant Gavel", IC.progression, "QI12", 0),
    Blas2Item("Cursed Letter, Page One", IC.progression, "QI14"),
    Blas2Item("Cursed Letter, Page Two", IC.progression, "QI16"),
    Blas2Item("Cursed Letter, Page Three", IC.progression, "QI18"),
    Blas2Item("Cursed Letter, Page Four", IC.progression, "QI20"),
    Blas2Item("Cursed Letter, Last Page", IC.progression, "QI22"),
    #Blas2Item("Unfinished Lullaby", IC.progression, "QI23,QI24,QI25,QI26", 0),
    #Blas2Item("Lullably of the White Shore", IC.progression, "QI27", 0),
    Blas2Item("Sculptor's Tool", IC.progression, "ST", 5),
    Blas2Item("Piece of the Lullaby", IC.progression, "UL", 5),
    Blas2Item("Broken Key", IC.progression, "QI28"),
    Blas2Item("Forgotten Tribute", IC.progression, "QI29,QI30,QI31", 3),
    Blas2Item("Abandoned Rosary Knot", IC.useful, "QI32,QI33,QI34,QI35", 4),
    Blas2Item("Stolen Pendant of Solitude", IC.filler, "QI36", 0),
    Blas2Item("Fervent Kiss", IC.progression, "QI37,QI38,QI39,QI40,QI41", 5),
    Blas2Item("Ornate Chalice", IC.useful, "QI42,QI43,QI44,QI45,QI46", 5),
    Blas2Item("Empty Receptacle", IC.useful, "QI47,QI48,QI49,QI50", 4),
    Blas2Item("Silver-Clad Crystal Shard", IC.useful, "QI51,QI52,QI53", 3),
    Blas2Item("Giant Rattle", IC.progression, "QI54"),
    Blas2Item("Remembrance of Proximo", IC.filler, "QI55"),
    Blas2Item("Wax Seed", IC.progression, "QI56,QI57,QI58,QI59,QI60,QI61", 6),
    Blas2Item("Remembrance of Cesareo", IC.filler, "QI62"),
    Blas2Item("Key of the Pilgrim", IC.progression, "QI63"),
    Blas2Item("Key of Endless Orison", IC.progression, "QI64"),
    Blas2Item("Key of Salt", IC.progression, "QI65"),
    Blas2Item("Key of the Council", IC.progression, "QI66"),
    Blas2Item("Mirrored Key", IC.progression, "QI67"),
    Blas2Item("Holy Oil of Everlasting Anointment", IC.progression, "QI68"),
    Blas2Item("Incense of the Envoys", IC.progression, "QI69", 0),
    Blas2Item("Steely Battle Lance", IC.useful, "QI70", 0),
    Blas2Item("Remembrance of Crisanta", IC.filler, "QI71"),

    # Quest Items (Mea Culpa)
    Blas2Item("Mud Key", IC.progression, "QI101"),
    Blas2Item("Ceramic Key", IC.progression, "QI103"),
    Blas2Item("Mea Culpa Hilt", IC.filler, "QI104", 0),
    Blas2Item("Imperfectus Lacrimatorio", IC.useful, "IL", 5),
    Blas2Item("Plenus Lacrimatorio", IC.useful, "QI110", 0),
    Blas2Item("Beatus Lacrimatorio", IC.useful, "QI111", 0),
    Blas2Item("Lump of Gold", IC.progression, "GL", 20),

    # Quest Items (The Third Sin)
    Blas2Item("Camafeo of Sister Captive", IC.filler, "QI112"),
    Blas2Item("Brother Asterion's Mask", IC.filler, "QI113"),
    Blas2Item("Lamp of the Whisper of the Mist", IC.progression, "QI201"),
    #Blas2Item("Broken Ring of Sealed Eyes", IC.progression, "QI202", 0),
    #Blas2Item("Broken Ring of Sealed Lips", IC.progression, "QI203", 0),
    #Blas2Item("Piece of cracked ceramic", IC.useful, "QI204", 0),
    #Blas2Item("Ceramic Offering", IC.useful, "QI205", 0),
    #Blas2Item("Piece of rusted silver", IC.useful, "QI207", 0),
    #Blas2Item("Silver Offering", IC.useful, "QI208", 0),
    #Blas2Item("Old Piece of Gold", IC.useful, "QI210", 0),
    #Blas2Item("Gold Offering", IC.useful, "QI211", 0),
    #Blas2Item("Fragment of Leg of Virtue", IC.filler, "QI213", 0),
    #Blas2Item("Urn of the Penitent of Virtue", IC.filler, "QI214", 0),
    #Blas2Item("Complete Ring of the Perfidy", IC.progression, "QI215", 0),
    #Blas2Item("Fragment of Helm of Virtue", IC.filler, "QI216", 0),
    #Blas2Item("Fragment of Breastplate of Virtue", IC.filler, "QI217", 0),
    Blas2Item("Crescencia's Veil", IC.filler, "QI218"),
    Blas2Item("Ceramic Offering", IC.useful, "CO", 4),
    Blas2Item("Fragment of Virtue", IC.filler, "FV", 3),
    Blas2Item("Gold Offering", IC.useful, "GO", 4),
    Blas2Item("Ring of the Perfidy", IC.progression, "RP", 2),
    Blas2Item("Silver Offering", IC.useful, "SO", 4),

    # Weapons
    Blas2Item("Veredicto", IC.progression, "Censer", 3),
    Blas2Item("Ruego Al Alba", IC.progression, "RosaryBlade", 3),
    Blas2Item("Sarmiento & Centella", IC.progression, "Rapier", 3),
    Blas2Item("Mea Culpa", IC.progression, "MeaCulpa", 2), # (DLC)
    Blas2Item("Embrujo", IC.progression, "Whip", 2), # (The Third Sin)

    # Abilities
    Blas2Item("Ivy of Ascension", IC.progression, "WallClimb"),
    Blas2Item("Passage of Ash", IC.progression, "AirJump"),
    Blas2Item("Mercy of the Wind", IC.progression, "AirDash"),
    Blas2Item("Scions' Protection", IC.progression, "MagicRingClimb"),
    Blas2Item("Broken Step", IC.progression, "GlassWalk"),

    # Miscellaneous
    Blas2Item("Cherub", IC.progression, "CH", 33),
    Blas2Mark("Marks of Martyrdom (5)", IC.useful, "MM|5", 2, 6),
    Blas2Mark("Marks of Martyrdom (4)", IC.useful, "MM|4", 3, 6),
    Blas2Mark("Marks of Martyrdom (3)", IC.useful, "MM|3", 4, 8),
    Blas2Mark("Marks of Martyrdom (2)", IC.useful, "MM|2", 3, 10),
    Blas2Mark("Marks of Martyrdom (1)", IC.useful, "MM|1", 35, 17),
    Blas2Item("Mark of the Preceptor", IC.useful, "MP|1", 14), # (Mea Culpa)
    Blas2Item("Mark of the Embrujo", IC.useful, "ME|1", 19), # (The Third Sin)
    Blas2Item("Tears of Atonement (10000)", IC.filler, "TA|10000", 1),
    Blas2Item("Tears of Atonement (5000)", IC.filler, "TA|5000", 7),
    Blas2Item("Tears of Atonement (3500)", IC.filler, "TA|3500", 3),
    Blas2Item("Tears of Atonement (2000)", IC.filler, "TA|2000", 5),
    Blas2Item("Tears of Atonement (1800)", IC.filler, "TA|1800", 2),
    Blas2Item("Tears of Atonement (1200)", IC.filler, "TA|1200", 3),
    Blas2Item("Tears of Atonement (1000)", IC.filler, "TA|1000", 1),
    Blas2Item("Tears of Atonement (800)", IC.filler, "TA|800", 8) 
]


filler_list: List[str] = [
    "Tears of Atonement (10000)",
    "Tears of Atonement (5000)",
    "Tears of Atonement (3500)",
    "Tears of Atonement (2000)",
    "Tears of Atonement (1800)",
    "Tears of Atonement (1200)",
    "Tears of Atonement (1000)",
    "Tears of Atonement (800)"
]


locked_items: Dict[str, str] = {
    "Z1064.i0": "Incense of the Envoys",
    "Z2834.l0": "Prayer of the Penitent One"
}


group_table: Dict[str, Set[str]] = {
    "bosskeys": {"Key of the Pilgrim",
                 "Key of Endless Orison",
                 "Key of Salt",
                 "Key of the Council",
                 "Mirrored Key"},

    "penitence": {"Soleá of Excommunication",
                  "Bleeding Chalice",
                  "The Oblivion",
                  "The Mournful",
                  "The Executed",
                  "The Crying"}
}
