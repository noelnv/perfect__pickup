import flightaware
import googlemaps
import config
import time


def format_time(epoch):
    return time.strftime("%a, %d %b %Y %I:%M %p %Z", time.localtime(epoch))


class DAO:

    def __init__(self):
        self.fa_client = flightaware.Client(config.FLIGHT_AWARE_USERNAME, config.FLIGHT_AWARE_API_KEY)
        self.gm_client = googlemaps.Client(config.GOOGLE_MAPS_API_KEY)

    def flights_by_flight_number(self, flight_number):
        payload = self.fa_client.flight_info(flight_number, 4)
        flights = payload['FlightInfoResult']['flights']
        flight_objs = list()
        for flight_dict in flights:
            f = Flight(flight_dict)
            if f.is_in_future():
                flight_objs.append(f)
        flight_objs.reverse()
        return flight_objs

    def trip_to_airport(self, flight, starting_location):
        result = self.gm_client.distance_matrix(origins=starting_location,
                                             destinations=flight.get_destination(),
                                             arrival_time=flight.get_arrival_time(),
                                             units='imperial')
        return Trip(result, flight)


class Trip:
    def __init__(self, data, flight):
        if data['status'] != 'OK':
            raise RuntimeError("Call to Google Maps API was not OK: ", data)
        self.data = data
        self.flight = flight

    def __str__(self):
        return self.get_origin_address() + " -> " + self.get_destination_address() + "\n" + self.get_distance_text() + " " + self.get_duration_text() + "\n" + "Leave at: " + format_time(self.get_departure_time())

    def get_destination_address(self):
        return self.data['destination_addresses'][0]

    def get_origin_address(self):
        return self.data['origin_addresses'][0]

    def get_duration_value(self):
        element = self.data['rows'][0]['elements'][0]
        return element['duration']['value']

    def get_duration_text(self):
        element = self.data['rows'][0]['elements'][0]
        return element['duration']['text']

    def get_distance_value(self):
        element = self.data['rows'][0]['elements'][0]
        return element['distance']['value']

    def get_distance_text(self):
        element = self.data['rows'][0]['elements'][0]
        return element['distance']['text']

    def get_departure_time(self):
        return self.flight.get_arrival_time() - self.get_duration_value()


class Flight:

    def __init__(self, data):
        self.data = data

    def __str__(self):
        ret_str = self.data['ident'] + '\n'
        ret_str += 'FROM:\t'
        ret_str += self.data['originCity'] + ': ' + self.data['originName'] + " ("+self.data['origin'] + ") "
        ret_str += "@ " + format_time(self.get_departure_time()) + "\n"
        ret_str += 'TO:\t'
        ret_str += self.data['destinationCity'] + ': ' + self.data['destinationName'] + " (" + self.data['destination'] + ") "
        ret_str += "@ " + format_time(self.get_arrival_time()) + ")\n"
        return ret_str

    def get_departure_time(self):
        filed = self.data['filed_departuretime']
        actual = self.data['actualdeparturetime']
        return actual if actual > 0 else filed

    def get_arrival_time(self):
        estimated = self.data['estimatedarrivaltime']
        actual = self.data['actualarrivaltime']
        return actual if actual > 0 else estimated

    def get_destination(self):
        return self.data['destination']

    def is_in_future(self):
        t = self.get_arrival_time()
        return t > time.time()
