# temp_calculator.py - gemaakt door Heorhii

print("=" * 40)
print("Temperatuuromrekening F → C")
print("=" * 40)

fahrenheit = float(input("Geef temperatuur in °F: "))

celsius = (fahrenheit - 32) * 5 / 9

print(f"{fahrenheit:.1f} °F = {celsius:.1f} °C")

celsius2 = float(input("Geef temperatuur in °C: "))

fahrenheit2 = (celsius2 * 9 / 5) + 32

print(f"{celsius2:.1f} °C = {fahrenheit2:.1f} °F")