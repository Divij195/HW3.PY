def recommend_clothing(temperature_celsius):
    """
    Recommends clothing based on the given temperature in Celsius.
    """
    if temperature_celsius >= 30:
        return "It's very hot! Wear light clothing like shorts and a t-shirt."
    elif 20 <= temperature_celsius < 30:
        return "It's warm. A t-shirt and jeans or light trousers should be comfortable."
    elif 10 <= temperature_celsius < 20:
        return "It's mild. Consider a light jacket or a sweater."
    elif 0 <= temperature_celsius < 10:
        return "It's cool. A warm jacket, sweater, and possibly a scarf are recommended."
    else: # temperature_celsius < 0
        return "It's cold! Dress in layers, including a heavy coat, hat, and gloves."

if __name__ == "__main__":
    try:
        temp_input = float(input("Enter the current temperature in Celsius: "))
        recommendation = recommend_clothing(temp_input)
        print(f"Clothing recommendation: {recommendation}")
    except ValueError:
        print("Invalid input. Please enter a numerical value for temperature.")