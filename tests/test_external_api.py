from unittest.mock import patch
from external_api import fetch_product


@patch("external_api.requests.get")
def test_fetch_product_handles_not_found(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {"status": 0}

    result = fetch_product("000000")
    assert result is None
