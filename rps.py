import random

bot_gen = random.randint(1,3) # generates bots move
if bot_gen == 1:
    pos = "rock" 
if bot_gen == 2:
    pos = "paper"
if bot_gen == 3:
    pos = "scissor"

start = input("Are you ready to start?: ") 
start = start.lower() #  converts input into lowercase
while start == "yes":
    p_move = input ("Enter your move [rock, paper or scissor]: ").lower() # states players move
    if p_move == "paper":
        if pos == "rock": # rock > paper
            print(f"woah! i chose {pos} and you chose {p_move} , {p_move} beats {pos} so you win!")
        elif pos == "scissor": # scissors > paper
            print(f"oof! i chose {pos} and you chose {p_move} , {pos} beats {p_move} so i win!")
    else:
        if p_move == "rock":
            if pos == "paper": # paper > rock
                print(f"oof! i chose {pos} and you chose {p_move} , {pos} beats {p_move} so i win!")
            elif pos == "scissor": # rock > scissors
                print(f"woah! i chose {pos} and you chose {p_move} , {p_move} beats {pos} so you win!")

        if p_move == "scissor": # player picks scissors
            if pos == "paper": # scissors > paper
                print(f"woah! i chose {pos} and you chose {p_move} , {p_move} beats {pos} so you win!")
            elif pos == "rock": # rock > scissors
                print(f"oof! i chose {pos} and you chose {p_move} , {pos} beats {p_move} so i win!")

    if p_move == pos: # if player chose the same as the computer 
        print(f"Sorry! we both picked {pos} - it is a draw :[")


    start2 = input("Would you like to play again? ") # player chooses to continue 
    start2 = start2.lower()
    
    bot_gen = random.randint(1,3) # generates bot's next move
    if bot_gen == 1:
        pos = "rock" 
    if bot_gen == 2:
        pos = "paper"
    if bot_gen == 3:
        pos = "scissor"
    
    if start2 != "yes": # must be exactly "yes" after converting to lowercase to continue
        print("Thank you for playing!")
        break # ends game