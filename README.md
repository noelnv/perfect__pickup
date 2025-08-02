# Perfect Pickup ✈️

**Never miss your flight again.** Perfect Pickup intelligently calculates when you should leave for the airport by combining real-time flight data with traffic-aware routing.

## 🎯 What It Does

Perfect Pickup solves a common travel problem: knowing exactly when to leave for the airport. By integrating FlightAware's real-time flight data with Google Maps' traffic predictions, it tells you the optimal departure time from any address.

### Key Features

- **Real-time Flight Tracking**: Fetches live flight information including delays and gate changes
- **Traffic-Aware Routing**: Calculates drive time considering current and predicted traffic conditions
- **Multiple Flight Options**: Handles flight numbers with multiple daily departures
- **Future-Only Filtering**: Automatically excludes past flights from results
- **RESTful API**: Clean API design for integration with other applications

## 🚀 Live Demo

```bash
$ python prototype/prototype.py
Please enter your flight number: UA336
1) UAL336
FROM:   Denver, CO: Denver Intl (KDEN) @ Wed, 02 Aug 2017 02:15 PM MDT
TO:     Chicago, IL: Chicago O'Hare Intl (KORD) @ Wed, 02 Aug 2017 06:34 PM CDT

Which flight? 1
From what address would you leave for the airport? 915 N Countryside Dr, Palatine, IL

915 North Countryside Drive, Palatine, IL 60067, USA -> Chicago O'Hare International Airport (ORD), 10000 Bessie Coleman Dr, Chicago, IL 60666, USA
26.8 mi 1 hour 2 mins
Leave at: Wed, 02 Aug 2017 05:32 PM CDT
```

## 🏗️ Architecture

### Core Components

- **`dao.py`**: Data Access Object handling API integrations and business logic
- **`flightaware.py`**: FlightAware API client for real-time flight data
- **`config.py`**: Environment-based configuration management
- **`prototype.py`**: Interactive command-line interface

### Data Models

- **Flight**: Represents flight information with departure/arrival times and airports
- **Trip**: Encapsulates route calculation with distance, duration, and optimal departure time
- **DAO**: Orchestrates data retrieval and processing

### External APIs

- **FlightAware FlightXML**: Real-time flight tracking and status
- **Google Maps Distance Matrix**: Traffic-aware route calculation and timing

## 📋 API Specification

The project includes a complete Swagger/OpenAPI specification (`api/swagger.yaml`) defining:

### Endpoints

- `GET /flight/{id}`: Retrieve flight details by flight number
- `POST /drive`: Calculate optimal departure time for airport trip

### Sample Response

```json
{
  "origin_address": "915 North Countryside Drive, Palatine, IL",
  "destination_address": "Chicago O'Hare International Airport",
  "duration_text": "1 hour 2 mins",
  "duration_value": 3720,
  "distance_text": "26.8 mi",
  "distance_value": 43129,
  "departure_time": 1501707120
}
```

## 🛠️ Setup & Installation

### Prerequisites

- Python 3.x
- FlightAware FlightXML account
- Google Maps API key

### Environment Variables

```bash
export FLIGHT_AWARE_USERNAME="your_username"
export FLIGHT_AWARE_API_KEY="your_api_key"
export GOOGLE_MAPS_API_KEY="your_google_maps_key"
```

### Installation

```bash
# Clone repository
git clone <repository-url>
cd perfect_pickup

# Install dependencies
pip install -r requirements.txt

# Run prototype
python prototype/prototype.py
```

### Running Tests

```bash
cd prototype
python -m unittest discover tests/
```

## 💡 Technical Highlights

### Smart Time Calculation
- Prioritizes actual departure/arrival times over scheduled times
- Automatically filters out past flights
- Handles timezone conversions and formatting

### Error Handling
- Robust API error handling with meaningful error messages
- Input validation for flight numbers and addresses
- Graceful degradation when services are unavailable

### Code Quality
- Comprehensive unit test coverage
- Clean separation of concerns
- RESTful API design following OpenAPI standards

## 🔮 Future Enhancements

- **Multi-modal Transport**: Support for public transit, rideshare, and walking
- **Calendar Integration**: Automatic flight detection from email/calendar
- **Mobile App**: Native iOS/Android applications
- **Weather Integration**: Factor weather delays into calculations
- **Notification System**: Proactive departure time alerts

## 📊 Use Cases

- **Frequent Travelers**: Optimize departure timing for regular routes
- **Travel Apps**: Integration component for comprehensive travel planning
- **Corporate Travel**: Standardize employee airport departure calculations
- **Travel Agencies**: Enhanced customer service with precise timing

---

*Perfect Pickup demonstrates integration of multiple APIs, real-time data processing, and practical problem-solving in a clean, extensible architecture.*