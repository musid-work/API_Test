import requests
from wrapper.request_wrapper import RequestWrapper


class TestGET:


    def test_get_request(self, pre_post_test):
        url = "https://jsonplaceholder.typicode.com/posts/1"
        response = RequestWrapper().send_request(url, method='GET')
        assert response.status_code == 200, f"Expected status code 200, but got {response.status_code}"
        assert response.json()["id"] == 1

    def test_get_request_with_session(self, pre_post_test):
        url = "https://jsonplaceholder.typicode.com/posts/1"
        response = RequestWrapper().send_request_with_session(url, method='GET')
        assert response.status_code == 200, f"Expected status code 200, but got {response.status_code}"
        assert response.json()["id"] == 1