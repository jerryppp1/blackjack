import random

def deal(deck, suits):
    hand = {}
    for i in range(2):
        random_card = random.choice(list(deck.items()))
        random_suit = random.choice(suits)
        hand[random_card[0] + " of " + random_suit] = random_card[1]

    return hand

def hit(hand, deck, suits):

    random_card = random.choice(list(deck.items()))
    random_suit = random.choice(suits)
    hand[random_card[0] + " of " + random_suit] = random_card[1]

    return hand