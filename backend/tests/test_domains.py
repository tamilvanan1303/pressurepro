import unittest

from app.domains import Domain, all_domains, register


class DomainTests(unittest.TestCase):
    def test_five_domains(self):
        self.assertEqual(len(all_domains()), 5)

    def test_fitness_ignores_speed(self):
        fitness = next(d for d in all_domains() if d.key == "fitness")
        self.assertNotIn("time_efficiency", fitness.weights)

    def test_bad_weights_rejected(self):
        for weights in ({"accuracy": .5}, {"stress": 1.0}, {"accuracy": 2.0, "completion": -1.0}):
            with self.assertRaises(ValueError):
                Domain("x", "X", weights)

    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            register(all_domains()[0])


if __name__ == "__main__":
    unittest.main()
