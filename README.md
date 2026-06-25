# WeatherPro

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Flet](https://img.shields.io/badge/Flet-UI-purple?logo=flutter&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Desktop-lightgrey)

A desktop weather application built with Python and Flet, featuring city-based weather data and fully animated backgrounds that respond dynamically to each weather condition — fire effects for sunny skies, dark fluid flames for heavy rain, and soft drifting clouds for overcast conditions.

---

## Features

- **Animated weather backgrounds** — each city triggers a unique particle-based animation rendered through layered radial gradients and async loops.
- **City selector** — switch between Madrid, London, and Berlin via a dropdown, with instant UI and animation updates.
- **Current conditions panel** — displays temperature, weather state, daily high/low, wind speed, humidity, and rain probability.
- **Hourly forecast strip** — icon-based preview of the next five time slots.
- **3-day outlook** — concise daily summary with weather icon and temperature range.
- **Glassmorphism UI** — semi-transparent cards with blurred borders on top of dynamic gradient backgrounds.

---

## Preview

> _Add a demo GIF or screenshot here._

---

## Getting Started

**Requirements:** Python 3.10 or higher.

```bash
# 1. Clone the repository
git clone https://github.com/mendezrodriguezpedrojose-bit/weatherpro.git
cd weatherpro

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python weatherapp.py
```

The application window opens at 430 × 900 px and is non-maximizable by design to preserve the mobile-like layout.

---

## Project Structure

```
weatherpro/
├── weatherapp.py       # Main application — UI, animation loops, and weather data
├── requirements.txt
├── LICENSE
├── CONTRIBUTING.md
└── README.md
```

---

## How It Works

Weather data is defined statically in a `WEATHER_DATA` dictionary. Each city entry carries its gradient palette, hourly icon sequence, and an `effect_type` field (`"fire"`, `"rain"`, or `"clouds"`). When a city is selected, an async loop (`animate_background_loop`) continuously repositions 35 layered blob containers using sine/cosine wave functions over an `animation_time` counter, producing smooth fluid motion. Each effect type uses a dedicated color set and movement pattern tuned to its visual character.

---

## License

Distributed under the MIT License. See [LICENSE](LICENSE) for details.
