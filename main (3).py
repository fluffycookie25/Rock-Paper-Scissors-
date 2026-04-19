import random
print('Lets play Rock Paper Scissors')
#create a list of play options
t = ['rock', 'paper', 'scissors']
# There should be a score for the number of turns
while True:
    try:
        turns = int(input("Best out of (3 or 5): "))
        if turns == 3 or turns == 5:
            break
        continue
    except ValueError:
        print("Invalid choice.")

necessary_wins = int(turns/2) + 1

player_wins = 0
computer_wins = 0

while True:

    while True:
        player = input(">>> Enter player play (rock, paper, scissors): ")
        if player in t:
            break
#assign a random play to the computer
    from random import randint
    computer = t[randint(0,2)]
    if player == computer:
        print('It is a tie')
    elif player == 'rock' and computer == 'paper':
        print('Computer wins, paper covers rock')
        computer_wins += 1
    elif player == 'rock' and computer == 'scissors':
        print('You win, rock smashes scissors')
        player_wins += 1
    elif player == 'paper' and computer == 'rock':
        print('You win, paper covers rock')
        player_wins += 1
    elif player == 'paper' and computer == 'scissors':
        print('Computer wins, scissors cut paper')
        computer_wins += 1
    elif player == 'scissors' and computer == 'rock':
        print('Computer wins, rock smashes scissors')
        computer_wins += 1
    elif player == 'scissors' and computer == 'paper':
        print('You win, scissors cut paper')
        player_wins += 1

    if player_wins == necessary_wins or computer_wins == necessary_wins:
        break
# Define the point system
if player_wins > computer_wins:
    print(f'>>> You win! <<<')
else:
    print(f'>>> Computer wins! <<<')

print(f'>>> You scored: {player_wins} point(s) <<<')
# Replay or not?
print("Do you want to play rock paper scissors again? (Yes/yes or No/no)")
ans = input()
if ans == 'Yes' or ans == 'yes':
    print("Press the run button at the top again")
if ans == 'No' or ans =='no':
    print("Thank you for spending your time to play this game. Hope you enjoyed the game. See you soon again :)")