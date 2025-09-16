
from math_logic import deal

def main():
    deck_list = {
        "Ace": 11, "King": 10, "Queen": 10, "Jack": 10,
        "Ten": 10, "Nine": 9, "Eight": 8, "Seven": 7,
        "Six": 6, "Five": 5, "Four": 4, "Three": 3, "Two": 2
    }

    game_run = True #loop check variable

    while game_run == True: # while loop start
        print("Hello and welcome to my BlackJack game!")
        answer = input("Type deal to start playing! ")

        if answer.lower() == "deal":  # Simplified check for 'deal' or 'Deal'

            print("=" *90)
            print("Here are your cards!")
            players_hand = deal(deck_list)  # Call the deal function for player's hand
            print(players_hand)
            print(f"Your card total right now is {sum(players_hand.values())}")

            print("=" *90)
            dealers_hand = deal(deck_list) #call the deal function for player's hand
            print("Here is the dealers cards!")
            print(dealers_hand)
            print(f"Dealer's card total right now is {sum(dealers_hand.values())}")

            if sum(players_hand.values()) < 21: # hit check
                print("Would you like to hit here? Yes or no?")

            elif sum(players_hand.values()) == 21: #blackjack check
                print("Congratulations! Natural 21!")

            elif sum(players_hand.values()) > 21: # checks to see if player busts
                print("Player bust! Better luck next time")


        elif answer.lower() == "quit": #quit check
            game_run = False 

        else: #loop wrap
            print("Error: Invalid input. Returning you to the start, please type 'deal' to play or quit to exit program.")
    
    
        

    

main()
