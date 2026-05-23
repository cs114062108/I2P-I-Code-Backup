class Animal():
    def __init__(self, name: str, atk: int, hp: int, defense: int, role: str):
        self.__name = name
        self.__atk = atk
        self.__hp = hp
        self.__defense = defense
        self.__role = role
        self.__state = "Alive"    
        
    @property
    def state(self):
        return self.__state
    
    @state.setter
    def state(self, state):
        if state == "Alive" or state == "Dead":
            self.__state = state
        else:
            raise ValueError(f"Animal().state must be \"Alive\" or \"Dead\", not \"{state}\"")

    def __str__(self):
        return f"{self.__role} {self.__name}: {self.__hp}"
    
    def attack(self, animal: "Animal"):
        if self.__state == "Alive":
            animal.defend(self.__atk, self.__role)
        else:
            print(f"{self.__name} is already dead")

    # My method
    def defend(self, atk, role):
        if self.__state == "Alive":
            if role == "Mage":
                atk += 0.8 * self.__atk
            if role == "Warrior":
                atk -= 0.75 * self.__defense
            else:
                atk -= self.__defense # attack should greater than defense, else no harm
            if self.__role == "Tank":
                atk /= 2
            if atk < 0: # attack should greater than defense, else no harm
                atk = 0
            self.__hp -= int(atk)
            if self.__hp <= 0:
                self.__hp = 0
                self.state = "Dead"
        else:
            print(f"{self.__name} is already dead")
    
# Write your code here
T, N = map(int, input().split())
animals = {}
for _ in range(N):
    line = input().split()
    name, atk, hp, defense, role = line[0], int(line[1]), int(line[2]), int(line[3]), line[4]
    animals[name] = Animal(name, atk, hp, defense, role)

for _ in range(T):
    animal_one, animal_two = input().split()
    animals[animal_one].attack(animals[animal_two])

for name, animal in animals.items():
    if animal.state == "Alive":
        print(animal)
#line_one = input().split()
