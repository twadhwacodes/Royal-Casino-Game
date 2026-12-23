import random
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"
a=random.randint(1,13)
b=random.randint(1,13)
c=random.randint(1,13)
d=random.randint(1,13)
e=random.randint(1,13)
f=random.randint(1,13)

list_1=[a,b,c]
list_2=[d,e,f]

print("Welcom to Royal Casino")
print(">>> Let's win")
print("-"*60)
print("Disclamer! ")
print("Please play at your own risk")
print("."*60)
print("Rules:- ")
print("* Player will be given three cards each.")
print("* The Player may place the bet after seeing his cards.")
print("* After each round the player may place more bet or may call.")
print("* Atlast the person with the hishest sum wins the whole pot.")

print("."*60)
print("* For each game there is a minimum buy in. ")
print("* In case while in the game you are out of funds.")
print("* You can always loan it from the casino.")
print("."*60)
print("Let the Bets Roll in")
print("."*60)
fund=int(input("Enter the amount of money in your wallet:- "))
buy_in=1000
wallet=fund-buy_in
if fund <0:
    print("."*60)
    print("Sorry you are broke!")
    print("You may please step out of the game")
else:
    print("The Buy in for the game is $",buy_in)
    print("The money in you wallet is $",wallet)
    if wallet<0:
        print("."*60)
        print("* You don't have enough money to place any bet")
        print("* You may please step out of the game")
    else:
        print("Let's get rolling")
        while True:
            bet_1=int(input("Player may place the first bet:- "))
            bet_2=random.randint(100,1000)
            print("-"*60)
            print("The bet placed by player_1 is $",bet_1)
            print("The bet placed by player_2 is $",bet_2)

            print("Player_1 your cards are as follows:- ")
            print(list_1)
            print("."*60)

            p_1=input("Do player_1 wish to place another bet or call off(Y/N) :- ").lower()
            if p_1 in [ "yes","y","n","no","nah","yeah"]:
                if p_1 in ["yes","y","yeah"]:
                    bet_3=int(input("Player may place the second bet:- "))
                    bet_4=random.randint(100,1000)
                    print("-"*60)
                    print("The bet placed by player_1 is $",bet_3)
                    print("The bet placed by player_2 is $",bet_4)
                    print("."*60)
                    p_2=input("Do player_1 wish to place another bet or call off(Y/N) :- ").lower()
                    if p_2 in [ "yes","y","n","no","nah","yeah"]:
                        if p_2 in ["yes","y","yeah"]:
                            bet_5=int(input("Player may place the third bet:- "))
                            bet_6=random.randint(100,1000)
                            print("-"*60)
                            print("The bet placed by player_1 is $",bet_5)
                            print("The bet placed by player_2 is $",bet_6)
                            print("."*60)
                            p_3=input("Do player_1 wish to place another bet or call off(Y/N) :- ").lower()
                            if p_3 in [ "yes","y","n","no","nah","yeah"]:
                                if p_3 in ["yes","y","yeah"]:
                                    bet_7=int(input("Player may place the fourth bet:- "))
                                    bet_8=random.randint(100,1000)
                                    print("-"*60)
                                    print("The bet placed by player_1 is $",bet_7)
                                    print("The bet placed by player_2 is $",bet_8)
                                    print("."*60)
                                    print("Player's may now show their hands")
                                    print("Player_1 :- ",list_1)
                                    print("Player_2 :- ",list_2)
                                    sum_1 = sum(list_1)
                                    sum_2=sum(list_2)
                                    bet_total=bet_1+bet_2+bet_3+bet_4+bet_5+bet_6+bet_7+bet_8
                                    
                                    if sum_1 > sum_2:
                                        print("You won !")
                                        print("Cashpool:- $",bet_total)
                                        break
                                    else:
                                        print("You Lost")
                                        print("Better luck next time !")
                                        break
                                elif p_3 in ["no","nah","n"]:
                                    print("."*60)
                                    print("Player's may now show their hands")
                                    print("Player_1 :- ",list_1)
                                    print("Player_2 :- ",list_2)
                                    sum_1 = sum(list_1)
                                    sum_2=sum(list_2)
                                    bet_total=bet_1+bet_2+bet_3+bet_4+bet_5+bet_6
                                    
                                    
                                    if sum_1 > sum_2:
                                        print("You won !")
                                        print("Cashpool:- $",bet_total)
                                        break
                                    else:
                                        print("You Lost")
                                        print("Better luck next time !")
                                        break
                        elif p_2 in ["no","nah","n"]:
                            print("."*60)
                            print("Player's may now show their hands")
                            print("Player_1 :- ",list_1)
                            print("Player_2 :- ",list_2)
                            sum_1 = sum(list_1)
                            sum_2=sum(list_2)
                            bet_total=bet_1+bet_2+bet_3+bet_4
                            
                            if sum_1 > sum_2:
                                print("You won !")
                                print("Cashpool:- $",bet_total)
                                break
                            else:
                                print("You Lost")
                                print("Better luck next time !")
                                break
                elif p_1 in ["nah","n","no"]:
                    print("."*60)
                    print("Player's may now show their hands")
                    print("Player_1 :- ",list_1)
                    print("Player_2 :- ",list_2)
                    sum_1 = sum(list_1)
                    sum_2=sum(list_2)
                    bet_total=bet_1+bet_2
                    
                    if sum_1 > sum_2:
                        print("You won !")
                        print("Cashpool:- $",bet_total)
                        break
                    else:
                        print("You Lost")
                        print("Better luck next time !")
                        break
            
                

            
