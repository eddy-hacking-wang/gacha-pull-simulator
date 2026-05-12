class Obtainable:
    def __init__(self, rarity, name):
        self._rarity = rarity
        self._name = name

    @property
    def name(self):
        return self._name
    
    @property
    def rarity(self):
        return self._rarity
    
    def rarityStars(self, rarity):
        return "✧" * rarity