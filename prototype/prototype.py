import dao

dao = dao.DAO()

# UA336
flightId = input('Please enter your flight number: ')

flights = dao.flights_by_flight_number(flightId)

i = 1
for flight in flights:
    print(str(i) + ") " + str(flight))
    print()
    i += 1

flightIndex = int(input('Which flight? ')) - 1

myFlight = flights[flightIndex]

fromAddr = input('From what address would you leave for the airport? ')

trip = dao.trip_to_airport(myFlight, fromAddr)

print(trip)








