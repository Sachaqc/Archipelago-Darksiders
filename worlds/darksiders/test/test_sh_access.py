from .bases import DSTestBase

class TestSerpentHoles(DSTestBase):

    def check_entrance_dependency(self, item_name: str, entrance_name: str):
        self.collect_all_but(item_name)
        self.assertFalse(self.can_reach_entrance(entrance_name))
        self.collect_by_name(item_name)
        self.assertTrue(self.can_reach_entrance(entrance_name))
    
    def test_vulgrim_sh(self) -> None:
        with self.subTest("Test that Serpent Holes access depend on the Serpent Holes item"):
            self.check_entrance_dependency(item_name = "Serpent Holes", entrance_name = "Vulgrim to Serpent Holes")
