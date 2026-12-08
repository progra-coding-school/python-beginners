
# Temperature Converter and Weather Advice Using Functions

def get_weather_details():
    city = input("Enter city name: ")
    temperature = float(input("Enter the temperature: "))

    # .upper() changes "c" into "C"
    unit = input("Enter the unit (C or F): ").upper()

    # .lower() changes "Yes" into "yes"
    raining = input("Is it raining? (yes/no): ").lower()
    return city, temperature, unit, raining


def convert_temperature(temperature, unit):

    if unit == "C":
        celsius = temperature
        fahrenheit = round((temperature * 9 / 5) + 32, 1)

    elif unit == "F":
        fahrenheit = temperature
        celsius = round((temperature - 32) * 5 / 9, 1)

    else:
        celsius = 0
        fahrenheit = 0

    return celsius, fahrenheit


def get_temperature_advice(celsius, unit):

    if unit != "C" and unit != "F":
        advice = "Invalid unit. Please enter C or F."

    elif celsius >= 40:
        advice = "Extreme heat! Stay indoors and drink lots of water."

    elif celsius >= 30:
        advice = "Hot day. Wear a cap and drink water."

    elif celsius >= 20:
        advice = "Pleasant weather. Enjoy outdoor play!"

    elif celsius >= 10:
        advice = "Cool weather. Wear a light sweater."

    else:
        advice = "Very cold! Wear warm clothes."

    return advice


def get_rain_advice(raining):

    if raining == "yes":
        rain_advice = "Carry an umbrella!"

    else:
        rain_advice = "No umbrella needed."

    return rain_advice


def display_report(city, celsius, fahrenheit, advice, rain_advice):
    print("\n----- WEATHER REPORT -----")
    print("City:", city)
    print("Temperature:", celsius, "°C =", fahrenheit, "°F")
    print("Advice:", advice)
    print("Rain:", rain_advice)


# Main Program

city, temperature, unit, raining = get_weather_details()

celsius, fahrenheit = convert_temperature(temperature, unit)

advice = get_temperature_advice(celsius, unit)

rain_advice = get_rain_advice(raining)

display_report(city, celsius, fahrenheit, advice, rain_advice)
