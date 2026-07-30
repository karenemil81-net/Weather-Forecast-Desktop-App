# Weather Forecast App

A desktop weather application built with **Python**, **PyQt5**, and weather APIs.

The application allows users to search for cities, view current weather conditions, check hourly and daily forecasts, and automatically detect their location.

---

## Features

* Search weather by city name
* Display current weather information:

  * Temperature
  * Humidity
  * Wind speed
  * Weather condition
* Weather icons from OpenWeatherMap
* Next hours forecast
* 5-day weather forecast
* Switch temperature between:

  * Celsius
  * Fahrenheit
* Automatic location detection
* User-friendly PyQt5 interface
* Error handling for invalid cities and API errors

---

## Screenshots

### Main Window

![Weather App](/screenshots/app.png)

---

## Technologies Used

* Python 
* PyQt5
* Requests
* OpenWeatherMap API
---

## How It Works

1. Enter a city name.
2. Click **Get Weather**.
3. The application requests weather data from OpenWeatherMap.
4. The application displays:

   * Current conditions
   * Weather details
   * Hourly forecast
   * Daily forecast
5. Users can switch between Celsius and Fahrenheit.
6. Users can use location detection to find weather automatically.


---

## Project Structure

```
Weather-App/
│
├── main.py
├── ui.py
├── get_weather.py
├── requirements.txt
├── README.md
├── screenshots/
│   └── app.png
└── .gitignore
```

---