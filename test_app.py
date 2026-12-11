import unittest
from app import response

class TestApp(unittest.TestCase):
    def test_health(self):
        self.assertEqual(response('/health'), (200, b'OK'))
    def test_missing(self):
        self.assertEqual(response('/missing')[0], 404)
