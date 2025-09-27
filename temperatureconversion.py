def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def main():
    while True:
        temp_str = input("Enter temperature (e.g. 30.5): ")
        try:
            temp = float(temp_str)
            break
        except ValueError:
            print("❌ Invalid number. Please try again.")

    while True:
        unit = input("Is that in Celsius or Fahrenheit? [C/F]: ").strip().upper()
        if unit in ("C", "F"):
            break
        print("❌ Please enter 'C' or 'F'.")

    if unit == "C":
        result = celsius_to_fahrenheit(temp)
        print(f"🌡️ {temp:.2f}°C is {result:.2f}°F.")
    else:
        result = fahrenheit_to_celsius(temp)
        print(f"🌡️ {temp:.2f}°F is {result:.2f}°C.")

if __name__ == "__main__":
    main()
