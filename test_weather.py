
import unittest
from unittest.mock import patch

import requests

from main import get_city_coordinates, get_weather


class TestWeatherReport(unittest.TestCase):

    @patch("main.requests.get")
    def test_city_coordinates(self, mock_get):
        mock_get.return_value.json.return_value = {
            "results": [
                {
                    "name": "Hyderabad",
                    "latitude": 17.38,
                    "longitude": 78.48
                }
            ]
        }
        mock_get.return_value.raise_for_status.return_value = None

        result = get_city_coordinates("Hyderabad")

        self.assertEqual(result["name"], "Hyderabad")
        self.assertEqual(result["latitude"], 17.38)

    @patch("main.requests.get")
    def test_unknown_city(self, mock_get):
        mock_get.return_value.json.return_value = {}
        mock_get.return_value.raise_for_status.return_value = None

        result = get_city_coordinates("UnknownCity123")

        self.assertIsNone(result)

    @patch("main.requests.get")
    def test_weather_data(self, mock_get):
        mock_get.return_value.json.return_value = {
            "daily": {
                "temperature_2m_max": [30],
                "temperature_2m_min": [22]
            }
        }
        mock_get.return_value.raise_for_status.return_value = None

        result = get_weather(17.38, 78.48)

        self.assertEqual(
            result["daily"]["temperature_2m_max"][0],
            30
        )

    @patch("main.requests.get")
    def test_timeout_error(self, mock_get):
        mock_get.side_effect = requests.exceptions.Timeout

        with self.assertRaises(requests.exceptions.Timeout):
            get_city_coordinates("Hyderabad")

    @patch("main.requests.get")
    def test_connection_error(self, mock_get):
        mock_get.side_effect = requests.exceptions.ConnectionError

        with self.assertRaises(requests.exceptions.ConnectionError):
            get_city_coordinates("Hyderabad")


if __name__ == "__main__":
    unittest.main()


