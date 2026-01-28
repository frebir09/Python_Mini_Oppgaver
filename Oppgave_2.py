while True:
    karakter = input("Skriv inn karakter. 0-100: ")
    if int(karakter) <= 35 and int(karakter) >= 1:
        print("Du stryker. Karakteren din er 1. Bedre lykke neste gang!")
        break
    elif int(karakter) > 35 and int(karakter) <= 50:
        print("Karakteren din er 2. Du kan bedre! Fortsett å jobbe hardt!")
        break
    elif int(karakter) > 50 and int(karakter) <= 65:
        print("Karakteren din er 3. Ikke stop å prøve! Du kan klare dette!")
        break
    elif int(karakter) > 65 and int(karakter) <= 80:
        print("Karakteren din er 4. Godt jobbet! Du er på rett vei!")
        break
    elif int(karakter) > 80 and int(karakter) <= 90:
        print("Karakteren din er 5. Kjempebra! Fortsett med det gode arbeidet!")
        break
    elif int(karakter) > 90 and int(karakter) <= 100:
        print("Karakteren din er 6. Fantastisk! Du er en ekte stjernestudent!")
        break
    elif int(karakter) == 0:
        print("Du klarte å ikke få et eneste poeng??? Imponerende på en merkelig måte! Neste gang, prøv å øve litt mer!")
        break
    else:
        print("Ugyldig karakter. Vennligst skriv inn et tall mellom 0 og 100.")
        continue