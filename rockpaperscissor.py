import random

def get_choices():
    player_choice = input("enter a choice (rock paper scisoor) ")
    
    option=["rock","paper","scisoor"]
    computer_choice=random.choice(option)
    choices={"player":player_choice,"computer":computer_choice}
    return choices

def check_win(player,computer):
    print(f"player chose {player}, computer chose {computer}")
    if player== computer :
        return "its a tie"
    elif player=='paper':
        if computer=='rock':
            return "you won"
        else:
             return "you lose"
    elif player == 'scisoor':
        if computer =='paper':
            return "you won"
        else:
            return "you lose"
    elif player =='rock':
        if computer == 'paper':
            return "you lose"
        else:
            return "you won"
choice= get_choices()
result=check_win(choice["player"],choice["computer"])
print(result)