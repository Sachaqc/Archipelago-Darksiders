from .bases import DSTestBase

from BaseClasses import EntranceType

class TestEntranceType(DSTestBase):

    def test_entrance_type(self) -> None:
        with self.subTest("Test that the entrance used for a two way entrance actually exists :"):
            self.assertIsNotNone(self.world.get_entrance("Anvil's Ford to Anvil's Ford Challenge Area"))

        with self.subTest("Test that the entrance used for a one way entrance actually exists :"):
            self.assertIsNotNone(self.world.get_entrance("Anvil's Ford Ulthane"))
            
        with self.subTest("Test that a two way entrance is only part of the relevant randomization_type :"):
            self.assertTrue(self.world.get_entrance("Anvil's Ford to Anvil's Ford Challenge Area").randomization_type == EntranceType.TWO_WAY)
            self.assertFalse(self.world.get_entrance("Anvil's Ford to Anvil's Ford Challenge Area").randomization_type == EntranceType.ONE_WAY)

        with self.subTest("Test that a two way entrance is only part of the relevant randomization_type :"):
            self.assertTrue(self.world.get_entrance("Anvil's Ford Ulthane").randomization_type == EntranceType.ONE_WAY)
            self.assertFalse(self.world.get_entrance("Anvil's Ford Ulthane").randomization_type == EntranceType.TWO_WAY)