
from math_logic import deal

def main():
    deck_list = {
        "Ace": 11, "King": 10, "Queen": 10, "Jack": 10,
        "Ten": 10, "Nine": 9, "Eight": 8, "Seven": 7,
        "Six": 6, "Five": 5, "Four": 4, "Three": 3, "Two": 2
    }

    game_run = True
    while game_run:
        print("Hello and welcome to my BlackJack game!")
        answer = input("Type deal to start playing! ")

        if answer.lower() == "deal":  # Simplified check for 'deal' or 'Deal'
            print("=================================================")
            print("Here are your cards!")
            players_hand = deal(deck_list)  # Call the deal function for player's hand
            print(players_hand)
            print("=================================================")
            dealers_hand = deal(deck_list)
            print("Here is the dealers cards!")
            print(dealers_hand)
            if players_hand.values < 21:
                print("you busted!")

        else:
            print("Error: Invalid input. Type 'deal' to play.")
            game_run = False  

main()
