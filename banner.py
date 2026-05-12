from player import Player
from character import Character
from database import threeStars, fourStars, standardFiveStars
from weaponEnum import obtainableType

import time
import random
from functools import reduce

class Banner:
    def __init__(self, name, characterName, damage, speed, softPity, hardPity):
        self.__name = name
        self.__characterName = characterName
        self.__damage = damage
        self.__speed = speed
        #Soft pity is not confirmed to actually exist in gacha games, but for this little project let's say the drop rate is 5x higher once 
        #you get past soft pity
        self.__softPity = softPity 
        self.__hardPity = hardPity
        self.__fourStarRate = 51 #5.1% base chance of getting a 4 star
        self.__fiveStarRate = 6 #0.6% base chance of getting a 5 star
    
    def rollOne(self, player: Player):
        #If you roll nine times and don't get a four or five star, then the tenth pull is guaranteed to be a four star or above.
        #If you roll hardPity - 1 times and don't get a five star, then the hardPityeth pull is guaranteed to be a five star.
        #If you pull a four star, then the four star counter resets but the five star one doesn't.
        #If you pull a five star at any time, then both counters reset. 
        #The default pull rate for a 4 star is 5.1, whereas for a 5 star it's 0.6.
        #This is not confirmed, but let's say that the chance of a guaranteed 5 star stays the same during the guaranteed
        #4-star-or-above pull and the 4 star takes up the rest of the chances. 
        #The workings of soft pity are not confirmed, so we'll just say that the 5 star rate doubles when you make it to
        #soft pity.

        if not player.consumePull():
            print("Roll failed.")
            return False
        
        pulledThing = self.__rollHelper(player)
        

        if pulledThing[1] == obtainableType.WEAPON:
            player.addWeapon(pulledThing[4], pulledThing[0], pulledThing[2], pulledThing[3], self.generateNewIdentifier(player))
        else:
            player.addCharacter(pulledThing[4], pulledThing[0], pulledThing[2], pulledThing[3])

        self.pullPreview(self.__findRarest((pulledThing,)))
        self.displayAllLoot((pulledThing,))
        self.displaySummary((pulledThing,))
    
    def rollTen(self, player: Player):
        #The gacha should tell you if you've pulled a 5 star before you cycle through your pulls
        if player.pulls < 10:
            print("Not enough pulls.")
            return False
        
        allPulls = []
        
        #So do the ten rolls.
        for i in range(10):
            if not player.consumePull():
                print("Roll failed.")
                return False

            pulledThing = self.__rollHelper(player)

            if pulledThing[1] == obtainableType.WEAPON:
                player.addWeapon(pulledThing[4], pulledThing[0], pulledThing[2], pulledThing[3], self.generateNewIdentifier(player))
            else:
                player.addCharacter(pulledThing[4], pulledThing[0], pulledThing[2], pulledThing[3])

            allPulls.append(pulledThing)

        self.pullPreview(self.__findRarest(allPulls))
        self.displayAllLoot(allPulls)
        self.displaySummary(allPulls)
        
        return True
    
    def __rollHelper(self, player: Player):
        if player.pullsWithoutFourStar == 10 and player.pullsWithoutFiveStar != self.__hardPity:
            #This means the four star counter has been reached.
            roll = random.randint(0, 999)

            fiveRate = self.__fiveStarRate if player.pullsWithoutFiveStar < self.__softPity else self.__fiveStarRate * 2

            if roll < fiveRate:
                return self.rollFiveStar(player)
            else:
                return self.rollFourStar(player)
        elif player.pullsWithoutFiveStar >= self.__softPity and player.pullsWithoutFourStar < self.__hardPity:
            #We're at soft pity
            roll = random.randint(0, 999)

            if roll < self.__fiveStarRate * 2:
                return self.rollFiveStar(player)
            elif roll < self.__fiveStarRate * 2 + self.__fourStarRate:
                return self.rollFourStar(player)
            else:
                return self.rollThreeStar(player)
        elif player.pullsWithoutFiveStar == self.__hardPity:
            return self.rollFiveStar(player)
        else:
            #Standard roll
            roll = random.randint(0, 999)

            if roll < self.__fiveStarRate:
                return self.rollFiveStar(player)
            elif roll < self.__fiveStarRate + self.__fourStarRate:
                return self.rollFourStar(player)
            else:
                return self.rollThreeStar(player)
    
    def rollFiveStar(self, player: Player):
        #Once it's determined that you'll get a five star, you have to decide which five star it is.
        #This should return a tuple.
        player.resetBoth()

        if player.lostFiftyFifty:
            #Guarantee the featured five star
            player.wonFiftyFifty()
            return (self.__name, obtainableType.CHARACTER, self.__damage, self.__speed, 5)
        else:
            #Do the fifty-fifty
            roll = random.randint(0, 999)

            if roll >= 500:
                #Give the featured five star
                return (self.__name, obtainableType.CHARACTER, self.__damage, self.__speed, 5)
            else:
                #Give a standard five star. I'm sorry for your loss.
                player.lostFiftyFifty() #Then flip the fifty-fifty bit to guarantee the win later
                return standardFiveStars[random.randint(0, len(standardFiveStars)-1)] + (5,)
    
    def rollFourStar(self, player: Player):
        player.resetFourStar()

        return fourStars[random.randint(0, len(fourStars)-1)] + (4,)
    
    def rollThreeStar(self, player: Player):
        return threeStars[random.randint(0, len(threeStars)-1)] + (3,)
    
    def generateNewIdentifier(self, player: Player):
        newid = 0
        weaponIds = player.getWeaponIds()

        while True:
            newid = random.randint(0, 999999)

            if not newid in weaponIds:
                break
        
        return newid
    
    def pullPreview(self, rarest: int):
        #You know when you pull in games and it shows you a little cutscene before you actually see what you pulled to get you
        #hyped? This is that.
        color = "placeholder"

        if rarest == 3:
            color = "azure"
        elif rarest == 4:
            color = "violet"
        elif rarest == 5:
            color = "brilliant golden"

        #This is what comes out
        print("*************************************************************\n") #This should also create a space below

        #Because the gacha is computer science themed, I'm gonna call a pull a variable.
        #Get it? Because variables store bits and theoretically it can be anything.

        print("You declare your variables and send them to the sky to get your assignment.")
        time.sleep(4)
        print(f"The sky calls back to you, responding with {color} light.")
        time.sleep(3)

        if (rarest == 5):
            print("Around you, the binary comes to life, lighting up the area around the sky.")
            time.sleep(3)
            print("The motherboard smiles down at you, and tells you her stories of promise and hope.")
            time.sleep(3)
            print("Go seize your story.")
            time.sleep(3)

        print("The bits flow to your hands, filled with ones and zeros.")
        time.sleep(2)

        print("\n*************************************************************")

        input("Input something to open up your variable(s).")
        return
    
    def displayAllLoot(self, lootList):
        reduce(lambda rarest, current: self.__displayLoot(current), lootList, 0)

    def __displayLoot(self, loot):
        #The format of loot is (name, type, damage, speed, rarity)

        rarity = "✧" * loot[4]

        if loot[4] == 5:
            print("The brilliant golden light emitted flows through you.")
            print(rarity)
            time.sleep(2)

        print("*************************************************************\n")

        print("Your variable has gotten an assignment.")
        print(f"{loot[0]} -- {rarity}")

        print("\n*************************************************************")
        
        input("Input something to proceed.")
        return
    
    def displaySummary(self, lootSummary):
        print("*************************************************************\n")

        for loot in lootSummary:
            rarity = "✧" * loot[4]
            print(f"{loot[0]} -- {rarity}")

        print("\n*************************************************************")

        input("Input something to proceed.")
        return
    
    def displayBanner(self, player: Player):
        print("()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()(\n")

        print(self.__name)
        print(f"{self.__characterName} -- ✧✧✧✧✧\n")

        print(f"You have {player.pulls} empty variables\n")
        print("r to fill one empty variable, t to fill ten empty variables, q to go back")
        print("\n)()()()()()()()()()()()()()()()()()()()()()()()()()()()()()()")
        return input(">")
    
    def __findRarest(self, lootSummary):
        return reduce(lambda rarest, current: current[4] if current[4] > rarest else rarest, lootSummary, 0)
