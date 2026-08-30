from Card import Card
from Deck import Deck
from Hand import Hand
from Player import Player

class Game:
    def __init__(self):
        self.deck = Deck()
        self.player = Player("You")
        self.dealer = Player("Dealer")

    def deal_initial_cards(self):
        for _ in range(2):
            self.player.hand.add_card(self.deck.deal())
            self.dealer.hand.add_card(self.deck.deal())

    def player_turn(self):
        while True:
            print(self.player)
            choice = input("Hit or stand? (h/s): ").lower()
            if choice == "h":
                self.player.hand.add_card(self.deck.deal())
                if self.player.is_busted():
                    print(self.player)
                    print("Bust")
                    return
                else:
                    return

    def dealer_turn(self):
        while self.dealer.hand.value < 17:
            self.dealer.hand.add_card(self.deck.deal())

    def determine_winner(self):
        if self.player.is_busted() or self.dealer.hand.value == 21:
            print("Dealer wins")
        elif self.dealer.is_busted():
            print(f"{self.player.name} wins")
        elif self.player.hand.value > self.dealer.hand.value:
            print(f"{self.player.name} wins")
        elif self.player.hand.value < self.dealer.hand.value:
            print("Dealer wins")
        elif self.player.hand.value == 21 and self.dealer.is_busted():
            print("Blackjack")
        else:
            print("Push")

    def play(self):
        self.deal_initial_cards()
        self.player_turn()
        if not self.player.is_busted():
            self.dealer_turn()
        self.determine_winner()