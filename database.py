#For the heck of it, let's make all of our gacha loot technology themed!
#The format of the tuple looks like (name, type, damage, speed)
from weaponEnum import obtainableType

threeStars = (
    ("Big Java Book", obtainableType.WEAPON, 10, 3),
    ("Milky Yellow Keycap", obtainableType.WEAPON, 3, 10),
    ("DDR5 RAM Stick", obtainableType.WEAPON, 5, 5),
    ("D-Flip-Flop", obtainableType.WEAPON, 2, 12),
    ("Little Hashmap", obtainableType.WEAPON, 1, 15),
    ("Cooling Module", obtainableType.WEAPON, 7, 4),
    ("Dynamic Array", obtainableType.WEAPON, 2, 13),
    ("Thread", obtainableType.WEAPON, 1, 15)
)

fourStars = (
    ("NVIDIA RTX 5070", obtainableType.WEAPON, 15, 5),
    ("Chic Gaming Mouse", obtainableType.WEAPON, 12, 7),
    ("Threadripper CPU", obtainableType.WEAPON, 14, 6),
    ("Light-up Lightsaber", obtainableType.WEAPON, 18, 3),
    ("Toaster Oven", obtainableType.WEAPON, 9, 16),
    ("Randy the Pi-creature", obtainableType.CHARACTER, 20, 15),
    ("Ms. Tarantula aka Webs", obtainableType.CHARACTER, 15, 20),
    ("Steve from Minecraft", obtainableType.CHARACTER, 20, 15),
    ("Dr. Mario", obtainableType.CHARACTER, 16, 19),
    ("Professor Oak", obtainableType.CHARACTER, 2, 35),
    ("Hackerling", obtainableType.CHARACTER, 22, 12)
)

standardFiveStars = (
    ("Edsger W. Dijkstra", obtainableType.CHARACTER, 3, 51),
    ("Alan Turing", obtainableType.CHARACTER, 26, 32),
    ("Grace Hopper", obtainableType.CHARACTER, 30, 30),
    ("Ada Lovelace", obtainableType.CHARACTER, 63, 1),
    ("Matti Luukainen", obtainableType.CHARACTER, 45, 15)
)

limitedFiveStars = (
    ("Agent Esmeralda", obtainableType.CHARACTER, 75, 30),
    ("NokiaBot", obtainableType.CHARACTER, 105, 2),
    ("SEGA AGES", obtainableType.CHARACTER, 30, 85)
)

#I should probably change this but it was added pretty late
bannerNames = (
  "The Agent in the Shadows",
  "Indestructible Will",
  "The Race of AGES"
)