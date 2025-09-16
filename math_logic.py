import random

def deal(deck):
    suits = ["Heart" , "Spade", "Clubs", "Diamonds"]
    card_in_play = {}
    random_card = random.choice(list(deck.items()))
    random_suit = random.choice(suits)
    card_in_play[random_card[0] + " of " + random_suit] = random_card[1]
        
    return card_in_play