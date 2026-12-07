from . import Blasphemous2TestBase
from .. import region_structure
from ..Locations import location_names
from ..Rules import Blas2Rules
from typing import List


class TestExtractedData(Blasphemous2TestBase):
    def test_extracted_locations(self) -> None:
        for l in region_structure.regions[0]["locations"]:
            #print(l)
            self.assertIn(l, location_names.keys())

    def test_extracted_rules(self) -> None:
        extracted_rules: List[str] = []

        for l in region_structure.locations:
            for o in l["logic"]:
                for r in o["item_requirements"]:
                    if r not in extracted_rules:
                        #print(r)
                        extracted_rules.append(r)

        rules = Blas2Rules(self.world).string_rules.keys()

        for r in extracted_rules:
            self.assertIn(r, rules)

