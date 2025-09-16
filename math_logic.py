import random

def deal(deck):
    suits = ["Heart" , "Spade", "Clubs", "Diamonds"]
    hand = {}
    for i in range(0,2):
        random_card = random.choice(list(deck.items()))
        random_suit = random.choice(suits)
        hand[random_card[0] + " of " + random_suit] = random_card[1]

        
    return hand