import random

riktig_tall = random.randint(1, 100)

forsok = 0

while True:
    try:
        gjetning = int(input("Gjett et tall mellom 1 og 100: "))
        if gjetning < 1 or gjetning > 100:
            print("Tallet må være mellom 1 og 100. Prøv igjen.")
            continue
        forsok += 1
        if gjetning > riktig_tall:
            print("For høyt! Prøv igjen.")
        elif gjetning < riktig_tall:
            print("For lavt! Prøv igjen.")
        else:
            print(f"Gratulerer! Du gjettet riktig tall: {riktig_tall}! Det tok deg bare {forsok} forsøk.")
            break
    except ValueError:
        print("Vennligst skriv inn et gyldig tall.")