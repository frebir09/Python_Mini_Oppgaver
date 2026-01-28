import random

class Player:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
        self.blocking = False

    def attack(self, other):
        if other.dodge():
            print(f"{self.name} angriper {other.name}, men {other.name} unngår angrepet!")
            return False
        damage = 10
        print(f"{self.name} angriper {other.name} for {damage} skade!")
        other.take_damage(damage)
        return True

    def take_damage(self, amount):
        if self.blocking:
            original_amount = amount
            amount = amount // 2
            print(f"{self.name} blokkerer og reduserer skaden! {original_amount} → {amount} skade")
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0

    def is_alive(self):
        return self.hp > 0
    
    def dodge(self):
        return random.random() < 0.2
    
    def block(self):
        self.blocking = True
        print(f"{self.name} tar en defensiv stilling og forbereder seg på å blokkere!")

    def show_status(self):
        status = "(Levende)" if self.is_alive() else "(Død)"
        print(f"{self.name} - HP: {self.hp} {status}")

    def spell(self, other):
        if random.random() < 0.2:
            chosen_spell = SPELLS[3]
        else:
            chosen_spell = random.choice(SPELLS[:3])
        
        if random.random() < chosen_spell["accuracy"]:
            other.take_damage(chosen_spell["damage"])
            print(f"{self.name} kaster {chosen_spell['name']} på {other.name} for {chosen_spell['damage']} skade!")
        else:
            print(f"{self.name} sin {chosen_spell['name']} mislykkes!")

SPELLS = [
    {"name": "Fireball", "damage": 30, "accuracy": 0.6},
    {"name": "Ice Spike", "damage": 20, "accuracy": 0.8},
    {"name": "Lightning", "damage": 35, "accuracy": 0.5},
    {"name": "Meteor", "damage": 50, "accuracy": 1.0}
]

character1 = Player("Fredrik", 100)
character2 = Player("Enemy", 50)

print("=== Startposisjon ===")
character1.show_status()
character2.show_status()

for runde in range(1, 4):
    print(f"\n--- Runde {runde} ---")
    
    character1.blocking = False
    
    for angrep_nr in range(1, 3):
        action = random.choice(["attack", "dodge", "spell", "block"])
        if action == "spell":
            character1.spell(character2)
        elif action == "block":
            character1.block()
        else:
            character1.attack(character2)
    
    if character2.is_alive():
        character2.attack(character1)
    
    print("\n--- Status etter runde ---")
    character1.show_status()
    character2.show_status()
    
    if not character2.is_alive():
        print(f"\n{character2.name} er beseiret! {character1.name} vinner!")
        break
    elif not character1.is_alive():
        print(f"\n{character1.name} er beseiret! {character2.name} vinner!")
        break