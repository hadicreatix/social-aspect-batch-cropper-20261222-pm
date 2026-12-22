import unittest
from aspect_crop import compute_crop_box


class TestAspectCrop(unittest.TestCase):
    def test_16x9_to_9x16(self):
        box = compute_crop_box(1920, 1080, 1080, 1920)
        self.assertEqual(box[3] - box[1], 1080)
        self.assertLess(box[2] - box[0], 1920)


if __name__ == "__main__":
    unittest.main()
