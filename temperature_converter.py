# Temperature Converter Program
# Supports conversion between Celsius, Fahrenheit, and Kelvin

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32


print("Temperature Converter")
print("Available scales: Celsius, Fahrenheit, Kelvin")

source = input("Enter source scale (C/F/K): ").strip().upper()
target = input("Enter target scale (C/F/K): ").strip().upper()
temperature = float(input("Enter temperature value: "))

# Validate input scales
valid_scales = ["C", "F", "K"]

if source not in valid_scales or target not in valid_scales:
    print("Invalid scale entered!")

# Same scale conversion
elif source == target:
    print("Converted Temperature:", temperature)

# Celsius conversions
elif source == "C" and target == "F":
    print("Converted Temperature:", celsius_to_fahrenheit(temperature))

elif source == "C" and target == "K":
    print("Converted Temperature:", celsius_to_kelvin(temperature))

# Fahrenheit conversions
elif source == "F" and target == "C":
    print("Converted Temperature:", fahrenheit_to_celsius(temperature))

elif source == "F" and target == "K":
    print("Converted Temperature:", fahrenheit_to_kelvin(temperature))

# Kelvin conversions
elif source == "K" and target == "C":
    print("Converted Temperature:", kelvin_to_celsius(temperature))

elif source == "K" and target == "F":
    print("Converted Temperature:", kelvin_to_fahrenheit(temperature))

# Invalid Kelvin values
if source == "K" and temperature < 0:
    print("Invalid temperature! Kelvin cannot be negative.")