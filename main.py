
from math_logic import deal, hit, player_total, dealer_play, ace_check

def main():

    deck_list = {
        "Ace": 11, "King": 10, "Queen": 10, "Jack": 10,
        "Ten": 10, "Nine": 9, "Eight": 8, "Seven": 7,
        "Six": 6, "Five": 5, "Four": 4, "Three": 3, "Two": 2
    }

    suits = ["Heart" , "Spade", "Clubs", "Diamonds"]

    game_run = True # loop check variable

    while game_run == True: # while loop start
        print("Hello and welcome to my BlackJack game!")
        answer = input("Now Type deal to start playing! or quit to exit! ")

        if answer.lower() == "deal":  # Simplified check for 'deal' or 'Deal'
            print("=" *90)
            print("Here are your cards!")
            players_hand = deal(deck_list, suits)  # Call the deal function for player's hand
            print(player_total(players_hand)) #display players hand and total
            print("=" *90)
            dealers_hand = deal(deck_list, suits) # call the deal function for player's hand

            if dealers_hand == players_hand: # ensures that the dealer does not get the same cards as the player
                dealers_hand = deal(deck_list, suits)
            else:
                print("Here is the dealers cards!")
                print(next(iter(dealers_hand.items()))) #shows only one card for dealer
                print(f"Dealer's card total right now is {(next(iter(dealers_hand.values())))}") 
                print("=" *90)
            
            while sum(players_hand.values()) < 21: # while loop for hits
                hit_answer = input("Would you like to hit here? Please enter Yes or No. ")
                if hit_answer.lower() == "yes": # hit checker
                    players_hand = hit(players_hand, deck_list,suits) # additional hit
                    print("=" *90)
                    print("Here is your new hand!")
                    print(player_total(players_hand))

                    if sum(players_hand.values()) > 21: # checks to see if player busts
                        print("=" *90)
                        print(f"Your total now is: {sum(players_hand.values())}")
                        print("Player bust! Better luck next time")
                        print("=" *90)
                        break
                        
                elif hit_answer.lower() == "no": # player stays
                    break  

            if sum(players_hand.values()) == 21 and len(players_hand) == 2: # player blackjack check
                print("Congratulations! Natural 21!")
                print("Lets see if the dealer can match you!")
                dealers_hand = dealer_play(hit, ace_check, dealers_hand, deck_list, suits, players_hand) # dealer hits

            elif sum(players_hand.values()) < 22 and sum(dealers_hand.values()) < 22: # triggers when player opts out from a hit
                print("Ok you decided not to hit!")
                print(player_total(players_hand))
                print("=" *90)
                print("Now for the dealer.")
                print(f"Dealer shows: {dealers_hand}")  
                print(f"Dealer's card value right now is {sum(dealers_hand.values())}")
                dealers_hand = dealer_play(hit, ace_check, dealers_hand, deck_list, suits, players_hand) # dealer hits
                print(dealers_hand)

        elif answer.lower() == "quit": # quit check
            game_run = False 

        else: # loop wrap
            print("Error: Invalid input. Returning you to the start, please type 'deal' to play or quit to exit program.")

    
        

    

main()
