import datetime
import requests
import logging
from requests import Session


class RequestWrapper:
    
    def __init__(self):
        self.session = Session()
        self.send_time = 0
        self.recv_time = 0

    def log_roundtrip(self, response, *args, **kwargs):
        self.recv_time = datetime.datetime.now().timestamp()
        req = response.request
        logging.info(f">>> REQUEST: {req.method} {req.url}")
        logging.info(f"Headers: {req.headers}")
        if req.body:
            logging.info(f"Body: {req.body}")

        logging.info(f"<<< RESPONSE: {response.status_code}")
        logging.info(f"Headers: {response.headers}")
        logging.info(f"Body: {response.text}\n")

        logging.info(f"Elapsed time: {response.elapsed.total_seconds()} seconds")
        #logging.info(f"Custom elapsed time1: {self.recv_time - self.send_time} seconds")
        #logging.info(f"Custom send time1: {response.elapsed.total_seconds() + self.recv_time} seconds")
        #logging.info(f"Custom send time2: {self.send_time} seconds")

    def send_request(self, url, method='GET', **kwargs):
        self.send_time = datetime.datetime.now().timestamp()
        return requests.request(
            method,
            url,
            **kwargs,
            hooks={'response': self.log_roundtrip}
        )

    def send_request_with_session(self, url, method='GET', **kwargs):
        self.send_time = datetime.datetime.now().timestamp()
        return self.session.request(
            method,
            url,
            **kwargs,
            hooks={'response': self.log_roundtrip}
        )

