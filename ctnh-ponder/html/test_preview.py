import unittest

from preview import HOME, collect


class SceneTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scenes = {s["title"][0]: s for s in collect(HOME.parents[2]/"CTNH-Modules/modules")}

    def test_coke_oven(self):
        scene = self.scenes["coke_oven_building"]
        self.assertEqual(scene["steps"], [0, 10, 110, 170, 230])
        text = next(e for e in scene["events"] if e[1] == "text")
        self.assertEqual(text[5], (3.5, 3, 2.5))
        self.assertIn("焦炉", text[3])

    def test_shared_board(self):
        a, b = (self.scenes["big_dam_"+name] for name in ("common", "work"))
        self.assertEqual(a["path"], b["path"])
        self.assertNotEqual(a["events"], b["events"])

    def test_linked_rotor(self):
        rotor = next(e for e in self.scenes["windmill_control_center_common"]["events"] if e[1]=="rotate")
        self.assertEqual(rotor[3:], [[0, 360, 0], 320, (10.5, 6.5, 12.5)])

    def test_index(self):
        self.assertGreaterEqual(len(self.scenes), 63)
        for key, scene in self.scenes.items():
            self.assertTrue(scene["blocks"], key)
            self.assertTrue(any(e[1]=="text" for e in scene["events"]), key)
            for e in scene["events"]:
                if e[1] in ("show", "hide", "move", "rotate", "outline"):
                    self.assertTrue(all(0 <= i < len(scene["blocks"]) for i in e[2]), key)


if __name__ == "__main__":
    unittest.main()
