import random

def rock_paper_scissors():
    print("=== Welcome to Rock-Paper-Scissors Game ===")

    options = ['rock', 'paper', 'scissors']
    user_score = 0
    computer_score = 0

    while True:
        print("\nChoose your option:")
        print("1. Rock")
        print("2. Paper")
        print("3. Scissors")
        print("4. Exit Game")

        user_input = input("Enter your choice (rock/paper/scissors) or 'exit' to quit: ").lower()

        if user_input == 'exit' or user_input == '4':
            print("\n👋 Thanks for playing!")
            print(f"Final Score -> You: {user_score}, Computer: {computer_score}")
            break

        if user_input not in options:
            print("❌ Invalid choice! Please type 'rock', 'paper', or 'scissors'.")
            continue

        computer_choice = random.choice(options)
        print(f"🤖 Computer chose: {computer_choice}")

     
        if user_input == computer_choice:
            print("🤝 It's a tie!")
        elif (user_input == 'rock' and computer_choice == 'scissors') or \
             (user_input == 'paper' and computer_choice == 'rock') or \
             (user_input == 'scissors' and computer_choice == 'paper'):
            print("🎉 You win this round!")
            user_score += 1
        else:
            print("💻 Computer wins this round!")
            computer_score += 1

        print(f"🔢 Current Score -> You: {user_score} | Computer: {computer_score}")

        
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            print("\n👋 Thanks for playing!")
            print(f"Final Score -> You: {user_score}, Computer: {computer_score}")
            break



rock_paper_scissors()