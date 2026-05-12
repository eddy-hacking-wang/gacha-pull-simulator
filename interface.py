from enum import Enum
from player import Player
from banner import Banner

class Interface:
  def __init__(self, player, banner):
    self.__player = player
    self.__banner = banner
    self.__currState = GameState.TITLE
    self.__characterIndex = None
    self.__weaponIndex = None
  
  def run(self):
    while True:
      if self.__currState == GameState.TITLE:
        command = self.printTitle()

        if command == "q":
          break
        else:
          self.__currState = GameState.MENU
      elif self.__currState == GameState.MENU:
        command = self.printMenu()

        if command == "c":
          self.__currState = GameState.ALLCHARACTERS
        elif command == "w":
          self.__currState = GameState.ALLWEAPONS
        elif command == "b":
          self.__currState = GameState.BANNER
        elif command == "q":
          self.__currState = GameState.TITLE
        elif command == "m":
          self.__currState = GameState.MARKET
      elif self.__currState == GameState.ALLCHARACTERS:
        command = self.__player.showCharacters()

        try:
          command = int(command)

          if command >= 0 and command < len(self.__player.characters):
            self.__characterIndex = command
            self.__currState = GameState.CHARACTER
          else:
            print("Index out of range.")
        except:
          if command == "q":
            self.__currState = GameState.MENU
      elif self.__currState == GameState.ALLWEAPONS:
        command = self.__player.showWeapons()

        try:
          command = int(command)

          if command >= 0 and command < len(self.__player.weapons):
            self.__weaponIndex = command
            self.__currState = GameState.WEAPON
          else:
            print("Index out of range")
        except:
          if command == "q":
            self.__currState = GameState.MENU
      elif self.__currState == GameState.CHARACTER:
        currCharacter = self.__player.characterAt(self.__characterIndex)
        command = currCharacter.display()

        if command == "e":
          #I'll implement equipping later
          newCommand = currCharacter.displayEquip(self.__player)

          try:
            newCommand = int(newCommand)

            if newCommand >= 0 and newCommand < len(self.__player.weapons):
              currCharacter.equipWeapon(self.__player.weapons[newCommand])
            else:
              print("Not a valid index.")
          except:
            if newCommand == "u":
              currCharacter.unequipWeapon()
            else:
              continue
        elif command == "q":
          self.__currState = GameState.ALLCHARACTERS
      elif self.__currState == GameState.WEAPON:
        currWeapon = self.__player.weaponAt(self.__weaponIndex)
        command = currWeapon.display()

        if command == "s":
          newCommand = self.__player.showSuperimposition(currWeapon)

          if isinstance(newCommand, int):
            self.__player.superimposeTwo(currWeapon, self.__player.weaponAt(newCommand))
        elif command == "e":
          newCommand = currWeapon.displayEquip(self.__player)

          try:
            newCommand = int(newCommand)

            if newCommand >= 0 and newCommand < len(self.__player.characters):
              self.__player.characters[newCommand].equipWeapon(currWeapon)
            else:
              print("Invalid index provided.")
          except:
            pass
        elif command == "q":
          self.__currState = GameState.ALLWEAPONS
      elif self.__currState == GameState.BANNER:
        command = self.__banner.displayBanner(self.__player)

        if command == "r":
          self.__banner.rollOne(self.__player)
        elif command == "t":
          self.__banner.rollTen(self.__player)
        elif command == "q":
          self.__currState = GameState.MENU
      elif self.__currState == GameState.MARKET:
        command = self.printMarket()

        if command == "b":
          number = input("How many do you want? I promise they're free.")

          try:
            number = int(number)
            self.__player.getPulls(number)
          except:
            print("An integer, please.")
        elif command == "q":
          self.__currState = GameState.MENU
      else:
        pass
  
  def printTitle(self):
    print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><\n")

    print("Welcome to...")
    print("THE COMPUTERVERSE")

    print("\n><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
    return input("Press q to exit, any other key to start")
  
  def printMenu(self):
    print("<><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><\n")

    print("c - See your characters")
    print("w - See your weapons")
    print("b - Send out variables")
    print("m - Go to marketplace")
    print("q - Quit to title")

    print("\n><><><><><><><><><><><><><><><><><><><><><><><><><><><><><><>")
    return input(">")
  
  def printMarket(self):
    print("wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww\n")

    print("b - Buy pulls (they're free)")
    print("q - Go back to the menu")

    print("\niiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii")
    return input(">")



class GameState(Enum):
  TITLE = 0
  MENU = 1
  ALLCHARACTERS = 2
  ALLWEAPONS = 3
  CHARACTER = 4
  WEAPON = 5
  BANNER = 6
  PULLING = 7
  MARKET = 8

