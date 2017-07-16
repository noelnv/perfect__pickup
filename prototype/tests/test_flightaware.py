import flightaware
import unittest
import os


class ClientTest(unittest.TestCase):

    def setUp(self):
        self.client = flightaware.Client(os.environ['FLIGHT_AWARE_USERNAME'], os.environ['FLIGHT_AWARE_API_KEY'])

    def tearDown(self):
        pass

    def test_auth_creation(self):
        self.client = flightaware.Client('tone', 'bone')
        auth = self.client.auth
        self.assertEqual(auth.username, 'tone')
        self.assertEqual(auth.password, 'bone')

    def test_flight_info(self):
        payload = self.client.flight_info('UA336', 15)
        self.assertIsNotNone(payload)
        self.assertIsNotNone(payload['FlightInfoResult'])
        self.assertIsNotNone(payload['FlightInfoResult']['flights'])
        for flight in payload['FlightInfoResult']['flights']:
            self.assertEqual(flight['ident'], 'UAL336')
            self.assertIsNotNone(flight['aircrafttype'])
            self.assertIsNotNone(flight['filed_ete'])
            self.assertGreater(flight['filed_time'], 0)
            self.assertGreater(flight["filed_departuretime"], 0)
            self.assertGreater(flight["filed_airspeed_kts"], 200)
            self.assertEqual(flight["filed_airspeed_mach"], "")
            self.assertGreater(flight["filed_altitude"], -1)
            self.assertIsNotNone(flight["route"])
            self.assertGreater(flight["actualdeparturetime"], -1)
            self.assertIsNotNone(flight["estimatedarrivaltime"])
            self.assertGreater(flight["actualarrivaltime"], -1)
            self.assertEqual(flight["diverted"], "")
            self.assertEqual(flight["origin"], "KDEN")
            self.assertEqual(flight["destination"], "KORD")
            self.assertEqual(flight["originName"], "Denver Intl")
            self.assertEqual(flight["originCity"], "Denver, CO")
            self.assertEqual(flight["destinationName"], "Chicago O'Hare Intl")
            self.assertEqual(flight["destinationCity"], "Chicago, IL")

if __name__ == '__main__':
    unittest.main()