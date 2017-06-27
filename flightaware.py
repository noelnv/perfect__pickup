import requests
from requests.auth import HTTPBasicAuth

_base_url = 'https://flightxml.flightaware.com/json/FlightXML2'


class Client:

    def __init__(self, username, api_key):
        self.auth = HTTPBasicAuth(username, api_key)

    def flight_info(self, ident, howmany):
        url = _base_url + '/FlightInfo'

        params = {
            'ident': ident,
            'howmany': howmany
        }

        response = requests.get(url, params, auth=self.auth)
        return response.json()


