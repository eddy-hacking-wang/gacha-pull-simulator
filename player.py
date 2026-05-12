#Every single player has a name, a collection of characters, and a number of pulls.
from character import Character
from weapon import Weapon
from typing import List
from functools import reduce

class Player:
    def __init__(self, name):
        self.__name = name
        self.__characters: List[Character] = []
        self.__weapons = []
        self.__pulls = 0
        self.__pullsWithoutFiveStar = 0 #This should reset whenever you pull a 5-star
        self.__pullsWithoutFourStar = 0 #This should reset whenever you pull a 4 or 5 star
        self.__lostFiftyFifty = False
    
    #Getters and setters
    @property
    def pulls(self):
        return self.__pulls
    
    @property
    def name(self):
        return self.__name
    
    @property
    def characters(self):
        return self.__characters
    
    @property
    def weapons(self):
        return self.__weapons

    @property
    def pullsWithoutFiveStar(self):
        return self.__pullsWithoutFiveStar
    
    @property
    def pullsWithoutFourStar(self):
        return self.__pullsWithoutFourStar
    
    @property
    def lostFiftyFifty(self):
        return self.__lostFiftyFifty
    
    def characterAt(self, i: int):
        return self.__characters[i]
    
    def weaponAt(self, i:int):
        return self.__weapons[i]
    
    def getPulls(self, numPulls: int):
        #Usually, you'd spend premium currency for this, but for this project pulls are free
        self.__pulls += numPulls
    
    #This should just consume a roll. The resetting and stuff is done in the banner.
    def consumePull(self):
        #Make sure you have enough pulls
        if self.__pulls < 1:
            print("You don't have enough rolls.")
            return False

        self.__pulls -= 1
        self.__pullsWithoutFiveStar += 1 #This should reset if it's at 90
        self.__pullsWithoutFourStar += 1 #This should reset if it's at 10
        return True

    def resetFourStar(self):
        self.__pullsWithoutFourStar = 0

    def resetBoth(self): #You never reset the five star without the four star too
        self.__pullsWithoutFiveStar = 0
        self.__pullsWithoutFourStar = 0
    
    def lostFiftyFifty(self):
        #I'm sorry for you if this happened
        self.__lostFiftyFifty = True

    def wonFiftyFifty(self):
        self.__lostFiftyFifty = False

    def addCharacter(self, rarity, name, damage, speed):
        currentCharacter = self.__checkForCharacter(name)

        if currentCharacter != None:
            currentCharacter.ascend()
        else:
            self.__characters.append(Character(rarity, name, damage, speed))
    
    def addWeapon(self, rarity, name, damage, speed, identifier):
        self.__weapons.append(Weapon(rarity, name, damage, speed, identifier)) #Weapons can be duplicated. Characters are ascended.
    
    def __checkForCharacter(self, name) -> Character:
        for character in self.__characters:
            if character.name == name:
                return character
        
        return None
    
    def getWeaponIds(self):
        return map(lambda curr: curr.identifier, self.weapons)
    
    def superimposeTwo(self, first, other):
        if first.name != other.name:
            print("Can't superimpose different kinds of weapons!")
            return False
        elif first.identifier == other.identifier:
            print("Can't superimpose a weapon with itself!")
            return False
        
        #Destroy the other item
        self.__weapons = list(filter(lambda curr: not (curr.name == other.name and curr.identifier == other.identifier) , self.__weapons))
        #I'm using functional lingo just because it's less work. I am aware that it creates a new data structure.

        #Advance the current one
        first.superimpositionHelper()

        return True

    #Visual stuff
    def showCharacters(self):
        print("-------------------------------------------------------------\n")
        print("MY CHARACTERS")

        #Tryna familiarize myself with functional programming in python
        for i in range(len(self.__characters)):
            print(f"{i}: {self.__characters[i].name} - {self.rarityStars(self.__characters[i].rarity)}")
        
        print("Enter the index of the character you want to examine, or q to go back:")
        print("\n-------------------------------------------------------------")
        return input(">")

    def showWeapons(self):
        print("-------------------------------------------------------------\n")
        print("MY WEAPONS")

        for i in range(len(self.__weapons)):
            print(f"{i}: {self.__weapons[i].name} - {self.rarityStars(self.__weapons[i].rarity)}")

        print("Enter the index of the weapon you want to examine, or q to go back:")
        print("\n-------------------------------------------------------------")
        return input(">")
    
    def showSuperimposition(self, weapon):
        validIndices = []

        print("-------------------------------------------------------------\n")
        print(f"Superimpose your {weapon.name} with what?")

        for i in range(len(self.__weapons)):
            if self.__weapons[i].name == weapon.name and self.__weapons[i].identifier != weapon.identifier:
                validIndices.append(i)
                print(f"{i}: {self.__weapons[i].name} - {self.rarityStars(self.__weapons[i].rarity)} - Superimposition {self.__weapons[i].superImposition}")

        print("Enter the index of the weapon you want to superimpose with, or anything else to cancel:")
        print("\n-------------------------------------------------------------")
        toReturn = input(">")

        try:
            toReturn = int(toReturn)

            if toReturn in validIndices:
                return toReturn
            else:
                return "q"
        except:
            return toReturn

    
    def rarityStars(self, rarity):
        return "✧" * rarity
