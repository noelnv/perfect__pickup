import time

import requests

import config

USERNAME = config.FLIGHT_AWARE_USERNAME
API_KEY = config.FLIGHT_AWARE_API_KEY

fxml_url = 'https://'+USERNAME+':'+API_KEY+'@flightxml.flightaware.com/json/FlightXML2/FlightInfo?ident=UA336&howmany=15'

response = requests.get(fxml_url)

payload = response.json()

flights = payload['FlightInfoResult']['flights']

for flight in flights:
    eta = flight['estimatedarrivaltime']
    print(time.strftime("%a, %d %b %Y %H:%M:%S +0000", time.localtime(eta)))





