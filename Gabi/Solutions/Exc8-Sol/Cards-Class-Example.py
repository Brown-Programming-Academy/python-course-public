# Created for: Introduction to Programming, Ariel University
# Class example - Deck of Cards (classes that use other classes + inheritance)
#
# We build it step by step:
#   Card  ->  CardPile  ->  Deck / Hand  ->  BlackjackHand  ->  a real game
# Each section ADDS to the previous ones, so run the file from the top.

import random

############### 1 - Card ############
# A card has two data attributes: rank (2..14) and suit.
# We keep the rank as a NUMBER inside (easy to compare), and only turn it
# into "J", "Q", "K", "A" when printing.

class Card:
    SUITS = ["♣", "♦", "♥", "♠"]                    # class variables - the same for every card
    NAMES = {11: "J", 12: "Q", 13: "K", 14: "A"}

    def __init__(self, rank, suit):
        if rank < 2 or rank > 14:
            raise ValueError("rank must be between 2 and 14")
        if suit not in Card.SUITS:
            raise ValueError("unknown suit " + str(suit))
        self.rank = rank
        self.suit = suit

    def get_rank(self):
        return self.rank

    def get_suit(self):
        return self.suit

    def __str__(self):
        if self.rank in Card.NAMES:
            return Card.NAMES[self.rank] + self.suit
        return str(self.rank) + self.suit

    def __eq__(self, other):
        return self.rank == other.rank and self.suit == other.suit

    def __lt__(self, other):
        # compare by rank first, if equal - by suit order (♣ < ♦ < ♥ < ♠)
        if self.rank != other.rank:
            return self.rank < other.rank
        return Card.SUITS.index(self.suit) < Card.SUITS.index(other.suit)


c1 = Card(12, "♥")
c2 = Card(14, "♠")
c3 = Card(7, "♦")
print(c1, c2, c3)                       # Q♥ A♠ 7♦
print(c1 < c2)                          # True
print(c1 == Card(12, "♥"))              # True
print(max(c1, c2, c3))                  # A♠        (max uses __lt__)
# >> Card(15, "♥")                      # ValueError: rank must be between 2 and 14


############### 2 - CardPile: the PARENT class ############
# A deck and a hand are both "a bunch of cards".
# Everything they have in common goes in ONE parent class.

class CardPile:
    def __init__(self):
        self.cards = []                 # a list of Card OBJECTS

    def add(self, card):
        self.cards.append(card)

    def take_top(self):
        if len(self.cards) == 0:
            raise ValueError("no cards left")
        return self.cards.pop()

    def shuffle(self):
        random.shuffle(self.cards)

    def __len__(self):
        return len(self.cards)

    def __str__(self):
        result = ""
        for card in self.cards:
            result += str(card) + " "
        return result


############### 3 - Deck and Hand: the CHILD classes ############
class Deck(CardPile):
    def __init__(self):
        CardPile.__init__(self)         # start with an empty pile (self.cards = [])
        for suit in Card.SUITS:         # then fill it with all 52 cards
            for rank in range(2, 15):
                self.add(Card(rank, suit))

    def deal(self, hands, n):
        """Give n cards to each hand in the list, one at a time, like a real dealer."""
        for i in range(n):
            for hand in hands:
                hand.add(self.take_top())


class Hand(CardPile):
    def __init__(self, owner):
        CardPile.__init__(self)
        self.owner = owner              # a hand ADDS an owner

    def sort(self):
        self.cards.sort()               # list.sort() uses Card.__lt__

    def __str__(self):                  # OVERRIDE - add the owner's name
        return self.owner + ": " + CardPile.__str__(self)


deck = Deck()
print(len(deck))                        # 52
print(deck)                             # 2♣ 3♣ 4♣ ... K♠ A♠   (in order)
deck.shuffle()                          # shuffle() comes from CardPile - we didn't write it again!

dana = Hand("Dana")
yossi = Hand("Yossi")
deck.deal([dana, yossi], 5)
print(len(deck))                        # 42
dana.sort()
yossi.sort()
print(dana)                             # Dana: 3♦ 7♣ 9♥ J♠ A♦       (random)
print(yossi)                            # Yossi: 2♠ 5♣ 5♥ Q♦ K♣     (random)

print(isinstance(dana, CardPile))       # True  - a Hand IS A CardPile
print(isinstance(dana, Deck))           # False


############### 4 - A tiny game: highest card wins ############
# Look how short the game is - all the work is already inside the classes.

deck = Deck()
deck.shuffle()
players = [Hand("Dana"), Hand("Yossi"), Hand("Noa"), Hand("Avi")]
deck.deal(players, 1)

best_player = players[0]
for p in players:
    print(p)
    if best_player.cards[0] < p.cards[0]:
        best_player = p
print("Winner:", best_player.owner)


############### 5 - BlackjackHand: a GRANDCHILD class ############
# CardPile -> Hand -> BlackjackHand
# Blackjack needs one more thing: the VALUE of a hand.
#   2..10 -> their number,  J Q K -> 10,  A -> 11 (or 1 if 11 makes us go over 21)

class BlackjackHand(Hand):
    def value(self):
        total = 0
        aces = 0
        for card in self.cards:
            r = card.get_rank()
            if r == 14:
                total += 11
                aces += 1
            elif r >= 11:
                total += 10
            else:
                total += r
        while total > 21 and aces > 0:  # turn aces from 11 into 1 until we're safe
            total -= 10
            aces -= 1
        return total

    def is_bust(self):
        return self.value() > 21

    def __str__(self):                  # override again - add the value
        return Hand.__str__(self) + "(" + str(self.value()) + ")"


h = BlackjackHand("Test")
h.add(Card(14, "♠"))
h.add(Card(13, "♥"))
print(h)                                # Test: A♠ K♥ (21)
h.add(Card(5, "♦"))
print(h)                                # Test: A♠ K♥ 5♦ (16)    - the ace became 1
# BlackjackHand has: add, take_top, shuffle, __len__ (CardPile), owner, sort (Hand), value, is_bust (its own)


############### 6 - Let's play Blackjack! ############
def play_blackjack():
    deck = Deck()
    deck.shuffle()
    player = BlackjackHand("You")
    dealer = BlackjackHand("Dealer")
    deck.deal([player, dealer], 2)

    # player's turn
    while not player.is_bust():
        print(player)
        choice = input("Hit or stand? (h/s): ")
        if choice == "h":
            player.add(deck.take_top())
        else:
            break

    if player.is_bust():
        print(player)
        print("Bust! Dealer wins")
        return

    # dealer's turn - the rule: must hit until 17 or more
    while dealer.value() < 17:
        dealer.add(deck.take_top())

    print(player)
    print(dealer)
    if dealer.is_bust() or player.value() > dealer.value():
        print("You win!")
    elif player.value() == dealer.value():
        print("Tie")
    else:
        print("Dealer wins")

play_blackjack()


############### 7 - Ideas to try in class ############
# 1) Add a method has_pair() to Hand that returns True if two cards have the same rank.
# 2) Add __add__ to CardPile so that  pile1 + pile2  returns a new pile with all the cards.
#    Which class should the result be? (CardPile? Hand? does it matter?)
# 3) Change play_blackjack so the player starts with 100 points and bets each round.
# 4) Why did we put shuffle() in CardPile and not in Deck? Would it make sense to shuffle a Hand?
