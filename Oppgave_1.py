navn = input("Skriv inn navnet/kallenavnet ditt: ")
favorittspill = input("Skriv inn favorittspillet ditt: ")
alder = input("Skriv inn alderen din: ")
navntype = input(f"Hei, {navn}! Er {navn} ditt ekte navn eller et kallenavn? ")

if navntype.lower() == "ekte navn":
    print(f"Hyggelig å møte deg, {navn}! Det er flott at du liker {favorittspill}.")
elif navntype.lower() == "kallenavn":
   bruker_i_spill = input(f"Kult kallenavn, {navn}! {favorittspill} høres ut som et spennende spill. Bruker du samme kallenavn i spillet også? ")
   if bruker_i_spill.lower() == "ja":
       print(f"Wow! For en kul gamertag du har, {navn}! Skulle ønske jeg var like kreativ som deg.")
   else:
       print(f"Det hadde vært en kul gamertag, men kanskje du har en enda kulere gamertag på lager! Vel, hyggelig å møte deg uansett, {navn}:")
else:
    print("Feil: Vennligst svar med 'ekte navn' eller 'kallenavn'.")

print(f"Du er {alder} år gammel, det betyr at du blir {int(alder) + 5} år etter 5 nye bursdager! Du har også et veldig kult {'navn' if navntype.lower() == 'ekte navn' else 'kallenavn'}, {navn}. Og smaken din i spill er imponerende! {favorittspill} er et flott spill!")