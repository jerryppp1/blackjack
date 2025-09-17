import random

def deal(deck, suits): # initial deal
    hand = {}
    for i in range(2):
        random_card = random.choice(list(deck.items()))
        random_suit = random.choice(suits)
        hand[random_card[0] + " of " + random_suit] = random_card[1]

    return hand

def hit(hand, deck, suits): # adds a another card to a hand

    random_card = random.choice(list(deck.items()))
    random_suit = random.choice(suits)
    hand[random_card[0] + " of " + random_suit] = random_card[1]

    return hand


def player_total(current_hand): # returns player total after a hit

    return current_hand, (f" Your current hand total is: {sum(current_hand.values())}")

def dealer_play(hit, ace_check, dealers_hand, deck, suits, players_hand): # starts when it's the dealers turn

    while sum(dealers_hand.values()) < 17 or sum(dealers_hand.values()) <= 17 and sum(dealers_hand.values()) < sum(players_hand.values()):
        dealers_hand = hit(dealers_hand, deck, suits)
        ace_check(dealers_hand)
        print(f"Dealers hand now is {dealers_hand} and their total now is {sum(dealers_hand.values())} ")
        print("="*90)

    if sum(dealers_hand.values()) > 21:
        return ("Dealer Busts. You Win!")
    elif sum(dealers_hand.values()) < sum(players_hand.values()):
        print("="*90)
        return ("Congratulations! You beat the dealer!")
    elif sum(dealers_hand.values()) > sum(players_hand.values()) and sum(dealers_hand.values()) <= 21:
        print("="*90)
        return ("Sorry you lose!")
    else:
        print("="*90)
        return("It's a Tie!")
    
def ace_check(current_hand):
    
    for i in current_hand.items():
        if i[1] == 11 and sum(current_hand.values()) >= 22:
            current_hand[i[0]] = 1
            return current_hand
            