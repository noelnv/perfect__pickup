import dao
import unittest


class DAOTest(unittest.TestCase):

    def setUp(self):
        self.dao = dao.DAO()

    def tearDown(self):
        pass

    def test_flight_by_number(self):
        flights = self.dao.flights_by_flight_number('UA336')
        self.assertIsNotNone(flights)
        for flight in flights:
            self.assertEqual(flight.data['ident'], 'UAL336')
            self.assertIsNotNone(flight.data['aircrafttype'])
            self.assertIsNotNone(flight.data['filed_ete'])
            self.assertGreater(flight.data['filed_time'], 0)
            self.assertGreater(flight.data["filed_departuretime"], 0)
            self.assertGreater(flight.data["filed_airspeed_kts"], 200)
            self.assertEqual(flight.data["filed_airspeed_mach"], "")
            self.assertGreater(flight.data["filed_altitude"], -1)
            self.assertIsNotNone(flight.data["route"])
            self.assertGreater(flight.data["actualdeparturetime"], -1)
            self.assertIsNotNone(flight.data["estimatedarrivaltime"])
            self.assertGreater(flight.data["actualarrivaltime"], -1)
            self.assertEqual(flight.data["diverted"], "")
            self.assertEqual(flight.data["origin"], "KDEN")
            self.assertEqual(flight.data["destination"], "KORD")
            self.assertEqual(flight.data["originName"], "Denver Intl")
            self.assertEqual(flight.data["originCity"], "Denver, CO")
            self.assertEqual(flight.data["destinationName"], "Chicago O'Hare Intl")
            self.assertEqual(flight.data["destinationCity"], "Chicago, IL")

            print(flight)

    def test_distance_matrix_for_flight(self):
        flights = self.dao.flights_by_flight_number('UA336')
        flight = flights[0]

        trip = self.dao.trip_to_airport(flight, '915 N Countryside Dr, Palatine, IL 60067')
        print(trip)