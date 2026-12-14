import pytest
import requests

from common.request_helper import RequestHelper


def test_request_timeout():
    client = RequestHelper("https://example.com")

    def mock_request(*args, **kwargs):
        raise requests.exceptions.Timeout("Request timed out")

    client.session.request = mock_request

    with pytest.raises(requests.exceptions.Timeout):
        client.get("/test")