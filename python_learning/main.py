import random


class Card:
    def __init__(self,rank,suit):
        self.rank = rank
        self.suit = suit
    def __str__(self): 
        return f"{self.rank['rank']} of {self.suit}"
class Deck:
    def __init__(self):
        self.cards = []
        self.suits = ["hearts", "diamonds", "clubs", "spades"]
        self.ranks = [
            {"rank": "A", "value": 11},
            {"rank": "2", "value": 2},
            {"rank": "3", "value": 3},
            {"rank": "4", "value": 4},
            {"rank": "5", "value": 5},
            {"rank": "6", "value": 6},
            {"rank": "7", "value": 7},
            {"rank": "8", "value": 8},
            {"rank": "9", "value": 9},
            {"rank": "10", "value": 10},
            {"rank": "J", "value": 10},
            {"rank": "Q", "value": 10},
            {"rank": "K", "value": 10},
        ]
        for suit in self.suits:
            for r in self.ranks:
                self.cards.append(Card(r, suit))
    def shuffle_deck(self):
        if len(self.cards) > 1:
            random.shuffle(self.cards)

    def deal_card(self, number):
        cards_dealt = []
        for x in range(number):
            if len(self.cards) > 0:
                card = self.cards.pop()
                cards_dealt.append(card)
        return cards_dealt 


class Hand:
    def __init__(self, dealer=False):
        self.cards = []
        self.value = 0
        self.dealer = dealer

    def add_card(self, card_list):
            self.cards.extend(card_list)
    def calculate_value(self):
        self.value = 0
        has_ace = False
        for card in self.cards:
            self.value += card.rank["value"]
            if card.rank["rank"] == "A":
                has_ace = True
        if has_ace and self.value > 21:
            self.value -= 10
    def get_value(self):
        self.calculate_value()
        return self.value
    def is_blackjack(self):
        return self.get_value() == 21 
    def show_hand(self):
        print('''{"Dealers'" if self.dealer else "Your"} hand: ''')
        for card,index in enumerate(self.cards):
            if index == 0 and self.dealer:
                print("Hidden card")
            print(card)
        if not self.dealer:
            print(f"Value: {self.get_value()}")
            print()

deck = Deck()
deck.shuffle_deck()

hand = Hand()
hand.add_card(deck.deal_card(2))
hand.show_hand()