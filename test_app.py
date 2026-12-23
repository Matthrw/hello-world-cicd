import unittest
from app import hello_world


class TestApp(unittest.testCase):
    def test_hello_world(self):
        self.assertEqual(hello_world(), "Hello, world")

if _name_ == "_main_":
    unittest.main()