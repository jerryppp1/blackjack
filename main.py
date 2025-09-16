
from math_logic import deal, hit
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
        answer = input("Type deal to start playing! or quit to exit! ")

        if answer.lower() == "deal":  # Simplified check for 'deal' or 'Deal'

            print("=" *90)
            print("Here are your cards!")
            players_hand = deal(deck_list, suits)  # Call the deal function for player's hand
            print(players_hand)
            print(f"Your card total right now is {sum(players_hand.values())}")

            print("=" *90)
            dealers_hand = deal(deck_list, suits) # call the deal function for player's hand
            if dealers_hand == players_hand: # ensures that the dealer does not get the same cards as the player
                dealers_hand = deal(deck_list, suits)
            else:
                print("Here is the dealers cards!")
                print(dealers_hand)
                print(f"Dealer's card total right now is {sum(dealers_hand.values())}")

            if sum(players_hand.values()) < 21: # hit check
               # print("Would you like to hit here? Please enter Yes or No?")
                hit_answer = input("Would you like to hit here? Please enter Yes or No? ")
                print(hit_answer)

                while hit_answer.lower=="yes": #while loop start for hits
                    hit_hand = hit(players_hand, deck_list,suits)# additional hit
                    players_hand = hit_hand 
                    print("Here is your new hand!")
                    print(players_hand)
                    print(f"Your total now is: {sum(players_hand.values())}")
                    hit_answer = input("Would you like to hit again?")
                        

                

                   
            elif hit_answer.lower() == "no":# player stays
                print(f"OK. your total remains at card value is! {sum(dealers_hand.values())}")



            elif sum(players_hand.values()) == 21: # player blackjack check
                print("Congratulations! Natural 21!")

            elif sum(players_hand.values()) > 21: # checks to see if player busts
                print("Player bust! Better luck next time")


        elif answer.lower() == "quit": # quit check
            game_run = False 

        else: # loop wrap
            print("Error: Invalid input. Returning you to the start, please type 'deal' to play or quit to exit program.")
            print("=" *90)
    
        

    

main()
