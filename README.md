# Weather Forecast & Alert Application

## Overview

Weather Forecast & Alert Application is a Python-based project that fetches real-time weather data using the OpenWeatherMap API and generates alerts for conditions like rain, storms, high temperature, and humidity.

The project also visualizes weather trends using charts and an interactive Streamlit dashboard.

---

## Features

- Real-time weather forecast
- City-wise weather search
- Rain and storm alerts
- High temperature alerts
- Humidity alerts
- CSV report generation
- Temperature visualization
- Streamlit dashboard

---

## Tech Stack

- Python
- requests
- pandas
- matplotlib
- streamlit
- python-dotenv
- OpenWeatherMap API

---

## Folder Structure

Weather-Forecast-Alert-Application/
│
├── data/
├── src/
├── outputs/
├── images/
├── reports/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── main.py
└── dashboard.py


---

## Installation

### Create Virtual Environment


python -m venv venv


### Activate Environment

#### Windows


venv\Scripts\activate

#### Mac/Linux

source venv/bin/activate
```

### Install Libraries


pip install -r requirements.txt
```

---

## API Setup

Create a `.env` file and add:


API_KEY=your_api_key_here


Get API key from:

https://openweathermap.org/api

---

## Run Project

### Terminal Version


python main.py


### Dashboard Version


streamlit run dashboard.py


---

## Outputs

- Weather Forecast Data
- Alert Messages
- CSV Report
- Temperature Chart
- Streamlit Dashboard

---

## Learning Outcomes

- API Integration
- JSON Parsing
- Data Analysis
- Visualization
- Dashboard Development
- GitHub Project Management

---

## Future Improvements

- SMS/Email Alerts
- AQI Monitoring
- AI-based Prediction
- Database Integration

---

## Author

Archana