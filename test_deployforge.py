import unittest
from deployforge import plan


class ReleasePlanTests(unittest.TestCase):
    def test_parallel_then_dependent(self):
        self.assertEqual(plan({"api": ["db", "cache"], "db": [], "cache": []}), [["cache", "db"], ["api"]])

    def test_invalid_plans(self):
        for graph in [{}, {"a": ["missing"]}, {"a": ["b"], "b": ["a"]}, {"a": "db"}]:
            with self.subTest(graph=graph), self.assertRaises(ValueError):
                plan(graph)
