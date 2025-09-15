import random
import os

# --- Load previous scores if available ---
score_file = "rps_scores.txt"
player_wins = 0
computer_wins = 0
ties = 0

if os.path.exists(score_file):
    with open(score_file, "r") as f:
        data = f.read().split(',')
        if len(data) == 3:
            player_wins, computer_wins, ties = map(int, data)

print("🎮 Welcome to Rock-Paper-Scissors! 🎮")
print("Type 'quit' anytime to exit.\n")

choices = ['rock', 'paper', 'scissors']
rounds = 0

def get_winner(player, computer):
    if player == computer:
        return 'tie'
    elif (player == 'rock' and computer == 'scissors') or \
         (player == 'paper' and computer == 'rock') or \
         (player == 'scissors' and computer == 'paper'):
        return 'player'
    else:
        return 'computer'

while True:
    player_choice = input("Choose rock, paper, or scissors: ").lower()
    if player_choice == 'quit':
        break
    if player_choice not in choices:
        print("❌ Invalid choice, try again.\n")
        continue

    computer_choice = random.choice(choices)
    print(f"💻 Computer chose: {computer_choice}")

    winner = get_winner(player_choice, computer_choice)
    rounds += 1

    if winner == 'player':
        player_wins += 1
        print("✅ You win this round!\n")
    elif winner == 'computer':
        computer_wins += 1
        print("❌ Computer wins this round!\n")
    else:
        ties += 1
        print("🤝 This round is a tie!\n")

# --- Save scores for next session ---
with open(score_file, "w") as f:
    f.write(f"{player_wins},{computer_wins},{ties}")

# --- Final Results ---
print("\n🏆 Game Over! 🏆")
print(f"Total rounds played: {rounds}")
print(f"Your wins: {player_wins}")
print(f"Computer wins: {computer_wins}")
print(f"Ties: {ties}")

if player_wins > computer_wins:
    print("🎉 Congratulations! You are the overall winner! 🎉")
elif computer_wins > player_wins:
    print("💻 Computer wins overall! Better luck next time.")
else:
    print("🤝 It's an overall tie!")
