from unittest.mock import patch
import requests

def get_user():
    response = requests.get("https://api.example.com/user")
    return response.json()

with patch("requests.get") as mock_get:
    mock_get.return_value.json.return_value = {
        "name": "Alice"
    }

    print(get_user())