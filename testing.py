from banner import Banner
from player import Player
from interface import Interface
import database
import random

def main():
  randomIndex = random.randint(0, len(database.limitedFiveStars)-1)

  randomLimited = database.limitedFiveStars[randomIndex]

  banner = Banner(database.bannerNames[randomIndex], randomLimited[0], randomLimited[2], randomLimited[3], 75, 90)

  me = Player("main")

  game = Interface(me, banner)

  game.run()

main()