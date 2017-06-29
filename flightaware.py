import requests
import logging
from requests.auth import HTTPBasicAuth

logging.basicConfig(level=logging.DEBUG)

_base_url = 'https://flightxml.flightaware.com/json/FlightXML2'


class Client:

    def __init__(self, username, api_key):
        self.auth = HTTPBasicAuth(username, api_key)

    def flight_info(self, ident, howmany):
        url = _base_url + '/FlightInfo'

        params = {
            'ident': ident,
            'howMany': howmany
        }

        response = requests.get(url, params, auth=self.auth)
        response.raise_for_status()
        logging.debug(response.text)
        return response.json()


