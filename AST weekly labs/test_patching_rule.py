from unittest.mock import patch
from app import fetch as fetch1
from app2 import fetch as fetch2


@patch("app.requests.get")
def test_app_patch(mock_get):
    mock_get.return_value.status_code = 200

    response = fetch1("https://example.com")

    assert response.status_code == 200
    mock_get.assert_called_once_with("https://example.com")


@patch("app2.get")
def test_app2_patch(mock_get):
    mock_get.return_value.status_code = 200

    response = fetch2("https://example.com")

    assert response.status_code == 200
    mock_get.assert_called_once_with("https://example.com")