# Unit tests for weather API logic
import unittest
from app.weather import get_temperature

class TestWeather(unittest.TestCase):
    def test_valid_place(self):
        temp, error = get_temperature("London")
        self.assertIsNone(error)
        self.assertIsInstance(temp, (int, float))

    def test_invalid_place(self):
        temp, error = get_temperature("InvalidPlace123")
        self.assertIsNotNone(error)
        self.assertIsNone(temp)

if __name__ == "__main__":
    unittest.main()
