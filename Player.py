from Hand import Hand

class Player:
    def __init__(self, name):
        self.name = name
        self.hand = Hand()

    def is_busted(self):
        return self.hand.value > 21

    def __str__(self):
        return f"{self.name}: {self.hand} (value: {self.hand.value})"