# IMPORTS
import streamlit as st
import requests


def show_farming_advice(daily_weather):
    st.subheader("Farming Advice for the Next 3 Days")

    # Open-Meteo gives us seven past days, then today, then the forecast.
    highs = daily_weather["temperature_2m_max"]
    precipitation = daily_weather["precipitation_sum"]
    if (
        len(highs) < 11
        or len(precipitation) < 11
        or None in highs[:11]
        or None in precipitation[4:11]
    ):
        st.info("There isn't enough daily weather data to show farming advice yet.")
        return

    # Compare the next three days' average high with the past week's average high.
    past_highs = highs[:7]
    forecast_highs = highs[8:11]
    past_average = sum(past_highs) / len(past_highs)
    forecast_average = sum(forecast_highs) / len(forecast_highs)
    temperature_change = forecast_average - past_average

    # Python's match/case picks the first case whose condition is true.
    match temperature_change:
        case change if change >= 2:
            st.info(
                "**Warmer than the past week's average.** Check soil moisture more often."
            )
        case change if change <= -2:
            st.info(
                "**Cooler than the past week's average.** "
                "If the soil is still moist, wait before watering again."
            )
        case _:
            st.info(
                "**Close to the past week's average.** Let soil moisture guide when you water."
            )

    st.caption(
        f"Average daily high: {past_average:.1f}°C over the past week and "
        f"{forecast_average:.1f}°C over the next three days."
    )

    # Check for heat from today through the forecast and very little recent rain.
    staying_hot = min(highs[7:11]) >= 32
    little_rain = max(precipitation[4:11]) < 1

    # Check whether all three upcoming days are forecast to be wet.
    repeated_rain = min(precipitation[8:11]) >= 10

    match (staying_hot and little_rain, repeated_rain):
        case (True, False):
            st.warning(
                "**Hot and dry stretch: crops may face water stress.** "
                "Set aside irrigation water, check the soil near the roots, "
                "and use mulch to help the soil hold moisture."
            )
        case (False, True):
            st.warning(
                "**Several wet days ahead: watch for pooling or local flooding.** "
                "Clear existing field drains before the rain, pause irrigation while "
                "the soil is wet, and check local flood advisories."
            )
        case _:
            st.caption("Check your field's soil before deciding whether to irrigate.")

    st.caption(
        "These tips use simple weather rules. Follow local drought and flood advisories."
    )


# Page Title
st.title("Weather App")

# API Key
api_key = st.secrets["api_key"]

# User can input name of city
user_input = st.text_input("Enter city: ")
st.caption(
    "Check your city's weather to see a crop-watering tip and two weeks of daily weather."
)

# Making a button to check the weather
if st.button("Check Weather"):
    # Condition for if user press button without entering anything in the input box
    if user_input.strip() == "":
        st.warning(
            "Please enter a real city name. Don't you dare click button without entering anything!"
        )

    else:
        st.write("Searching for weather...")

        # Get data from the url. For degrees celcius, use units = metric. For farenheit, use units = imperial.
        weather_data = requests.get(
            f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&units=metric&APPID={api_key}"
        )
        # status code checks to see what happens to the requests for weather in HTTP
        # Status code 200 means its working successfully
        if weather_data.status_code == 200:
            st.success("Weather information retrieved!")

            # Convert JSON data into dictionary
            weather = weather_data.json()

            # Getting some weather information
            city = weather["name"]
            temperature = weather["main"]["temp"]
            humidity = weather["main"]["humidity"]
            description = weather["weather"][0]["description"]
            wind_speed = weather["wind"]["speed"]

            # Displaying the weather
            st.subheader("The Current Weather")

            st.write("City: ", city)
            st.write("Temperature: ", temperature, "°C")
            st.write("Humidity: ", humidity, "%")
            st.write("Conditions: ", description)
            st.write("Wind Speed: ", wind_speed, "m/s")

            # Give watering advice with every result, with a warning at 32°C or above.
            st.subheader("Crop-Watering Tip")
            if temperature >= 32:
                st.warning(
                    "Hot weather tip: Set aside water for your crops. "
                    "If the soil is dry, water early in the morning."
                )
            else:
                st.info(
                    "Check the soil before watering. If it is still moist, wait before watering again."
                )

            # Use the same city's coordinates to get daily weather from Open-Meteo.
            coordinates = weather["coord"]
            try:
                weekly_response = requests.get(
                    "https://api.open-meteo.com/v1/forecast",
                    params={
                        "latitude": coordinates["lat"],
                        "longitude": coordinates["lon"],
                        "daily": "temperature_2m_min,temperature_2m_max,precipitation_sum",
                        "timezone": "auto",
                        "past_days": 7,
                        "forecast_days": 8,  # Open-Meteo counts today as the first day.
                    },
                    timeout=10,
                )
                weekly_response.raise_for_status()
                daily_weather = weekly_response.json()["daily"]
            except (requests.RequestException, ValueError, KeyError):
                st.warning(
                    "Couldn't load the daily weather. Please try again in a moment."
                )
            else:
                show_farming_advice(daily_weather)

                # Make one Markdown row per date. The pipes separate the columns.
                rows = []
                for index, date in enumerate(daily_weather["time"]):
                    low = daily_weather["temperature_2m_min"][index]
                    high = daily_weather["temperature_2m_max"][index]
                    precipitation = daily_weather["precipitation_sum"][index]
                    rows.append(f"| {date} | {low} | {high} | {precipitation} |")

                # Markdown tables use the same renderer as regular page text.
                table_header = (
                    "| Date | Low (°C) | High (°C) | Precipitation (mm) |\n"
                    "| --- | --- | --- | --- |\n"
                )

                # The first seven rows are the past week. Skip today's row for the forecast.
                st.subheader("Past 7 Days")
                st.markdown(table_header + "\n".join(rows[:7]))

                st.subheader("Next 7 Days")
                st.markdown(table_header + "\n".join(rows[8:]))

        else:
            st.error("Unable to retrive weather information")
