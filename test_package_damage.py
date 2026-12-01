import unittest

from package_damage import predict_condition


class PackageDamageTests(unittest.TestCase):
    def test_low_risk_package_is_intact(self):
        self.assertEqual(predict_condition(2, 40, 8), "intact")

    def test_invalid_humidity_is_rejected(self):
        with self.assertRaises(ValueError):
            predict_condition(2, 120, 8)


if __name__ == "__main__":
    unittest.main()
