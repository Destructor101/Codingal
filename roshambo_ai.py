import random
import sys

def get_player_move():
    while True:
        move = input("Please pick between rock, paper and scissors: ").strip().lower()
        if move in ["rock", "paper", "scissors"]:
            return move

def get_ai_move(history):
    moves = ["rock", "paper", "scissors"]
    counter_move = None
    if history:
        recents = {"rock" : 0, "paper": 0, "scissors": 0}
        for i, move in enumerate(reversed(history)):
            if i > 9:
                break
            recents[move] += 1
        counter_move = counter[max(recents, key=recents.get)]
    if counter_move: moves.append(counter_move)
    return random.choice(moves)

def determine_winner(player, ai):
    win = "Draw"
    if counter[player] == ai:
        win = "AI"
    elif counter[ai] == player:
        win ="Player"
    if win == "Draw":
        print("Its a draw!")
    else: print(win, "wins!")
    return win


def display_score(wins, rounds):
    print("Number of rounds played: " + str(rounds))
    print("Player wins:", str(wins["Player"]) + ", AI wins:", str(wins["AI"]) + ", Draws:", str(wins["Draw"]))
    winner = "Player" if wins["Player"] > wins["AI"] else "AI" if wins["Player"] < wins["AI"] else "Draw"
    print("Overall winner: " + winner)

counter = {"rock": "paper", "paper": "scissors", "scissors": "rock"}
rounds = 0
wins = {"AI": 0, "Player": 0, "Draw": 0}
player_move_history = []

print("Hey, welcome to a game of Rock, Paper, Scissors")
while True:
    rounds += 1
    ai_move = get_ai_move(player_move_history)
    player_move = get_player_move()
    wins[determine_winner(player_move, ai_move)] += 1
    while True:
        exit = input("Do you want to exit? (yes/no)").strip().lower()
        if exit in ["n", "no"]:
            break
        elif exit in ["y", "yes"]:
            display_score(wins, rounds)
            print("Thanks for playing :)")
            sys.exit()
        else:
            print("Invalid input. Try again.")
    player_move_history.append(player_move)





