from Card import Card

class Hand:
    def __init__(self):
        self.cards = []

    def add_card(self, card):
        self.cards.append(card)

    @property
    def value(self):
        total = sum(card.value for card in self.cards)
        num_aces = sum(1 for card in self.cards if card.rank == "Ace")

        while total > 21 and num_aces > 0:
            total -= 10
            num_aces -= 1

        return total

    def __str__(self):
        return ", ".join(str(card) for card in self.cards)
