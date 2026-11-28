from .bases import DSTestBase

class TestSerpentHoles(DSTestBase):

    def check_entrance_dependency(self, item_name: str, entrance_name: str):
        self.collect_all_but(item_name)
        self.assertFalse(self.can_reach_entrance(entrance_name))
        self.collect_by_name(item_name)
        self.assertTrue(self.can_reach_entrance(entrance_name))
    
    def test_anvil_ford_sh(self) -> None:
        with self.subTest("Test that Serpent Holes access in Anvil's Ford Access Tunnel depend on the Serpent Holes item"):
            self.check_entrance_dependency(item_name = "Serpent Holes", entrance_name = "Anvil's Ford Access Tunnel to Serpent Holes")

    def test_ashlands_sh(self) -> None:
        with self.subTest("Test that Serpent Holes access in Ashlands Access Tunnel depend on the Serpent Holes item"):
            self.check_entrance_dependency(item_name = "Serpent Holes", entrance_name = "Ashlands Access Tunnel to Serpent Holes")

    def test_broken_stairs_sh(self) -> None:
        with self.subTest("Test that Serpent Holes access in Broken Stairs depend on the Serpent Holes item"):
            self.check_entrance_dependency(item_name = "Serpent Holes", entrance_name = "Broken Stairs to Serpent Holes")

    def test_choking_grounds_sh(self) -> None:
        with self.subTest("Test that Serpent Holes access in Choking Grounds depend on the Serpent Holes item"):
            self.check_entrance_dependency(item_name = "Serpent Holes", entrance_name = "Choking Grounds to Serpent Holes")

    def test_crossroads_sh(self) -> None:
        with self.subTest("Test that Serpent Holes access in Crossroads depend on the Serpent Holes item"):
            self.check_entrance_dependency(item_name = "Serpent Holes", entrance_name = "Crossroads to Serpent Holes")

    def test_drowned_pass_sh(self) -> None:
        with self.subTest("Test that Serpent Holes access in Drowned Pass Access Tunnel depend on the Serpent Holes item"):
            self.check_entrance_dependency(item_name = "Serpent Holes", entrance_name = "Drowned Pass Access Tunnel to Serpent Holes")

    def test_dry_road_sh(self) -> None:
        with self.subTest("Test that Serpent Holes access in Dry Road depend on the Serpent Holes item"):
            self.check_entrance_dependency(item_name = "Serpent Holes", entrance_name = "Dry Road to Serpent Holes")

    def test_leviathan_drift_sh(self) -> None:
        with self.subTest("Test that Serpent Holes access in Leviathan's Drift depend on the Serpent Holes item"):
            self.check_entrance_dependency(item_name = "Serpent Holes", entrance_name = "Leviathan's Drift to Serpent Holes")

    def test_scalding_gallow_sh(self) -> None:
        with self.subTest("Test that Serpent Holes access in Scalding Gallow depend on the Serpent Holes item"):
            self.check_entrance_dependency(item_name = "Serpent Holes", entrance_name = "Scalding Gallow to Serpent Holes")

    def test_twilight_cathedral_sh(self) -> None:
        with self.subTest("Test that Serpent Holes access in Twilight Cathedral depend on the Serpent Holes item"):
            self.check_entrance_dependency(item_name = "Serpent Holes", entrance_name = "Twilight Cathedral to Serpent Holes")
