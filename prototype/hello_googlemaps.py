import googlemaps
import time
import config
gmaps = googlemaps.Client(key=config.GOOGLE_MAPS_API_KEY)


arrival_time = int(time.mktime(time.strptime('2017-07-05 12:34:00', '%Y-%m-%d %H:%M:%S')))

print(arrival_time)

result = gmaps.distance_matrix(origins="915 N Countryside Dr",
                               destinations="KORD",
                               arrival_time=arrival_time)


print(result)