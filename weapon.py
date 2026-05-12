from obtainable import Obtainable

class Weapon(Obtainable):
    def __init__(self, rarity, name, damageIncrease, speedIncrease, identifier):
        super().__init__(rarity, name)
        self.__equipped = None #Which character has equipped it?
        self.__damageIncrease = damageIncrease
        self.__speedIncrease = speedIncrease
        self.__superImposition = 0 #Superimposition works differently from eidolons, so superimposing will be handled in another class.
        self.__identifier = identifier

    @property
    def damageIncrease(self):
        return self.__damageIncrease

    @property
    def speedIncrease(self):
        return self.__speedIncrease
    
    @property
    def identifier(self):
        return self.__identifier
    
    @property
    def superImposition(self):
        return self.__superImposition
    
    @property
    def equipped(self):
        return self.__equipped

    def equipOn(self, character):
        if (self.__equipped != None):
            print(f"You must unequip from {character._name} first.")
            return
        
        self.__equipped = character

    def unequip(self):
        if (self.__equipped != None):
            self.__equipped = None
        else:
            print(f"{self.name} is already unequipped")
    
    def superimpositionHelper(self):
        self.__damageIncrease += 5
        self.__speedIncrease += 5
        self.__superImposition += 1
        
    #Display stuff
    def display(self):
        print("-------------------------------------------------------------\n")
        print(f"{self.name} - {self.rarityStars(self.rarity)}\n")

        print(f"Damage Increase: {self.__damageIncrease}")
        print(f"Speed Increase: {self.__speedIncrease}")
        print(f"Equipped on: {self.__equipped.name if self.__equipped else "Nobody"}")
        print(f"Superimposition: {self.__superImposition}\n")

        print("s to superimpose, e to equip, q to go back")
        print("-------------------------------------------------------------\n")
        return input(">")
    
    def displayEquip(self, player):
        print("-------------------------------------------------------------\n")
        print("Equip on whom?")

        for i in range(len(player.characters)):
            print(f"{i} - {player.characters[i].name} - Currently using {player.characters[i].weapon.name if player.characters[i].weapon else "nothing"}")

        print("Enter the index of the character to equip it on, anything else to cancel.")
        print("-------------------------------------------------------------\n")
        return input(">")