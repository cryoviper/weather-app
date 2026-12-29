# Nimbus · Weather App

Search any city or use your location to see current conditions, the next 24 hours and a 7-day forecast. The background changes with the weather and time of day.

**Live:** https://cryoviper.github.io/weather-app/

## Features

- City search with live suggestions and keyboard navigation (↑ ↓ Enter Esc)
- "My location" uses browser geolocation and [BigDataCloud](https://www.bigdatacloud.com/docs/article/why-is-reverse-geocoding-api-free) to display the city, region and country. Device coordinates are rounded to three decimal places before requests and local storage. The forecast remains available if the name lookup fails.
- Current temperature, feels like, humidity, wind and UV index
- City-local times even when the browser is in another timezone. The API supplies local timestamps, so the app formats them without a second timezone conversion.
- 24-hour strip with rain chance, and a 7-day forecast with range bars on a shared scale
- °C / °F toggle, remembered between visits
- Recent searches saved in `localStorage`
- Background colour reacts to the weather (clear, clouds, rain, snow, storm, fog) and day/night
- Loading skeletons and friendly error messages
- Responsive from 360px phones to desktop; accessible labels and focus states

## Tech

- Vanilla JavaScript (ES modules), HTML, CSS. No framework, no build step.
- [Open-Meteo](https://open-meteo.com) forecast and geocoding APIs (free, **no API key**)
- `Intl.DateTimeFormat` to show times in the city's own timezone

## Run locally

```bash
git clone https://github.com/cryoviper/weather-app.git
cd weather-app
npx serve .      # or: python -m http.server 8000
```

Then open the URL it prints. (Opening `index.html` directly also works in most browsers.)

## Why the forecast uses city time

The live clock uses the returned IANA time zone. The separate weather timestamp refers to model data. With timezone set to auto, Open-Meteo sends dates and times in the city’s local clock. Parsing those as the viewer’s time and converting them again changes the hour. Nimbus formats the received clock fields directly. To check this, compare Tokyo in two browser time zones. The same forecast should show the same weekday and hour.

---

Built by [Praveen Sinwar](https://github.com/cryoviper).
