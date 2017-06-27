import config
import flightaware

# UA336
flightId = input('Please enter your flight number: ')

params = {
    'flightId': flightId
}

faClient = flightaware.Client(config.FLIGHT_AWARE_USERNAME, config.FLIGHT_AWARE_API_KEY)

data = faClient.flight_info(flightId, 15)

print(data)






