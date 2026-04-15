import unittest
from core.analysis import probability_total_goals_over

class TestAnalysis(unittest.TestCase):
    def test_probability_range(self):
        prob = probability_total_goals_over(2.5, 2.8)
        self.assertGreaterEqual(prob, 0.0)
        self.assertLessEqual(prob, 1.0)

if __name__ == "__main__":
    unittest.main()
