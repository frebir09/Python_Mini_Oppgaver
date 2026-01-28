forbudte_ord = ["drittsekk", "idiot", "stygg", "tulling", "feit", "feite", "hater", "fuck", "bastard", "jævla", "helvete", "faen"]
def sjekk_forbudte_ord(melding):
    melding_lower = melding.lower()
    funnet_ord = []
    for ord in forbudte_ord:
        if ord in melding_lower:
            funnet_ord.append(ord)
    return funnet_ord

while True:
    melding = input("Skriv inn en melding: ")
    resultat = sjekk_forbudte_ord(melding)
    if resultat:
        ord_tekst = ', '.join(resultat)
        print(f"Ordet '{ord_tekst}' er forbudt! Prøv igjen.")
        continue
    else:
        print("Meldingen din er akseptabel og sendt.")
        break