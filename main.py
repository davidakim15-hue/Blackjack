from Card import Card
from Deck import Deck
from Hand import Hand
from Player import Player
from Game import Game

class main:
    def __init__ (self):
        self.game = Game()
        self.game.play()

if __name__ == "__main__":
    Game()