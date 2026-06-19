while True:

    print("\n===== MENU =====")
    print("1. BTW berekenen")
    print("2. Temperatuur omrekenen")
    print("3. Stoppen")

    keuze = input("Maak een keuze: ")

    if keuze == "1":

        bedrag = float(input("Bedrag excl. BTW: "))
        tarief = int(input("BTW-tarief (6, 12 of 21): "))

        btw_bedrag = bedrag * (tarief / 100)
        totaal = bedrag + btw_bedrag

        print(f"BTW-bedrag: €{btw_bedrag:.2f}")
        print(f"Totaal: €{totaal:.2f}")

    elif keuze == "2":

        fahrenheit = float(input("Temperatuur in °F: "))
        celsius = (fahrenheit - 32) * 5 / 9

        print(f"{fahrenheit:.1f} °F = {celsius:.1f} °C")

    elif keuze == "3":

        print("Programma gestopt.")
        break

    else:

        print("Ongeldige keuze.")