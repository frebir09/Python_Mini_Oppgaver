items = {}
def add_item(item, items):
    item = item.capitalize()
    if item in items:
        items[item] += 1
        print(f"{item} er nå {items[item]} stykk i handlekurven.")
    else:
        items[item] = 1
        print(f"{item} har blitt lagt til i handlekurven.")

while True:
    vare = input("Legg til noe i handlekurven din (eller skriv 'ferdig' for å avslutte): ")
    if vare == "":
        print("Du må skrive inn en vare!")
        continue
    elif vare.lower() == "ferdig":
        break
    else:
        add_item(vare, items)

if vare == "" or vare.lower() == "ferdig":
    print("Handlekurven din er ferdig.")

for nummer, (vare, antall) in enumerate(items.items(), 1):
    print(f"{nummer}. {vare} x {antall}")
print(f"Totalt antall varer: {sum(items.values())}")