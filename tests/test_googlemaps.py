import unittest
import googlemaps
import os
import time
import json


class ClientTest(unittest.TestCase):
    def setUp(self):
        self.client = googlemaps.Client(key=os.environ['GOOGLE_MAPS_API_KEY'])

    def tearDown(self):
        pass

    def test_distance_matrix_airport(self):
        arrival_time = int(time.mktime(time.strptime('2017-07-05 12:34:00', '%Y-%m-%d %H:%M:%S')))
        result = self.client.distance_matrix(origins="915 N Countryside Dr",
                                             destinations="ORD",
                                             arrival_time=arrival_time,
                                             units='imperial')

        print(json.dumps(result))

        self.assertEqual(result['status'], 'OK')
        self.assertEqual(len(result['destination_addresses']), 1)
        self.assertEqual(result['destination_addresses'][0], "O'Hare International Airport (ORD), 10000 W O'Hare Ave, Chicago, IL 60666, USA")
        self.assertEqual(len(result['origin_addresses']), 1)
        self.assertEqual(result['origin_addresses'][0], "915 N Countryside Dr, Palatine, IL 60067, USA")
        self.assertEqual(len(result['rows']), 1)
        self.assertEqual(len(result['rows'][0]['elements']), 1)
        element = result['rows'][0]['elements'][0]
        self.assertEqual(element['status'], 'OK')
        self.assertIsNotNone(element['distance'])
        self.assertEqual(element['distance']['text'], '17.9 mi')
        self.assertEqual(element['distance']['value'], 28738)
        self.assertIsNotNone(element['duration'])
        self.assertEqual(element['duration']['text'], '23 mins')
        self.assertEqual(element['duration']['value'], 1367)
