from obtainable import Obtainable
from weapon import Weapon

class Character(Obtainable):
    def __init__(self, rarity, name, damage, speed):
        super().__init__(rarity, name)
        self.__weapon: Weapon = None
        self.__damage = damage
        self.__speed = speed
        self.__eidolon = 0 #This is for duplicate characters

    @property
    def weapon(self):
        return self.__weapon
    
    def equipWeapon(self, weapon: Weapon):
        if self.__weapon != None:
            print("Doing this will replace the current weapon.")
            self.__weapon.unequip()

        if weapon.equipped != None:
            print("The weapon is already equipped on another character. Doing this will unequip it from that character.")
        
        self.__weapon = weapon
        self.__damage += weapon.damageIncrease
        self.__speed += weapon.speedIncrease
        weapon.equipOn(self)
    
    def unequipWeapon(self):
        if self.__weapon == None:
            print("You don't have a weapon.")
            return
        
        self.__damage -= self.__weapon.damageIncrease
        self.__speed -= self.__weapon.speedIncrease
        self.__weapon.unequip()
        self.__weapon = None
    
    def ascend(self):
        self.__eidolon += 1 #Generally, there should be a limit for this but there isn't any other currency in this simulator
        self.__damage += 5
        self.__speed += 5 #In a traditional gacha game, each eidolon gives special properties, but for now I'll just boost the basic stats

    #Display stuff
    def display(self):
        print("-------------------------------------------------------------\n")
        print(f"{self.name} - {self.rarityStars(self.rarity)}\n")

        print(f"Damage: {self.__damage}")
        print(f"Speed: {self.__speed}")
        print(f"Weapon: {self.__weapon.name if self.__weapon else "nothing"}")
        print(f"Eidolon: {self.__eidolon}")

        print("e to equip weapon, q to go back")
        print("\n-------------------------------------------------------------")
        return input(">")
    

    def displayEquip(self, player):
        print("-------------------------------------------------------------\n")

        for i in range(len(player.weapons)):
            print(f"{i}: {player.weapons[i].name} - {player.rarityStars(player.weapons[i].rarity)} - Currently equipped by {player.weapons[i].equipped.name if player.weapons[i].equipped else "nobody"}")

        print("Enter the index of the weapon you want to equip, u to unequip a weapon, anything else to cancel")
        print("\n-------------------------------------------------------------")
        return input(">")

        

    