import random
from Card import Card

class Deck:
    RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
    SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]

    def __init__(self):
        self.cards = [Card(rank, suit) for rank in Deck.RANKS for suit in Deck.SUITS]
        random.shuffle(self.cards)

    def deal(self):
        return self.cards.pop()