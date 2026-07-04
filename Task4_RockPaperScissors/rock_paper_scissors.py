# Rock Paper Scissors Game
# CodSoft Python Programming Internship - Task 4

import random

player_score = 0
computer_score = 0
draw_score = 0

choices = ["rock", "paper", "scissors"]

while True:

    print("\n" + "=" * 45)
    print("       ROCK PAPER SCISSORS")
    print("=" * 45)

    print("1. Play Game")
    print("2. View Score")
    print("3. Exit")

    choice = input("\nEnter your choice (1-3): ")

    if choice == "1":

        while True:

            print("\nLet's Play!")

            player_choice = input("Enter Rock, Paper or Scissors: ").strip().lower()

            if player_choice not in choices:
                print("\nInvalid Choice!")
                print("Please choose Rock, Paper or Scissors.")
                continue

            print(f"\nYou chose: {player_choice.capitalize()}")

            computer_choice = random.choice(choices)

            print(f"Computer chose: {computer_choice.capitalize()}")

            # Winner Logic

            if player_choice == computer_choice:

                draw_score += 1

                print("\n🤝 It's a Draw!")

            elif (

                (player_choice == "rock" and computer_choice == "scissors") or
                (player_choice == "paper" and computer_choice == "rock") or
                (player_choice == "scissors" and computer_choice == "paper")

            ):

                player_score += 1

                print("\n🎉 You Win!")

            else:

                computer_score += 1

                print("\n💻 Computer Wins!")

            print("\nCurrent Score")
            print("-" * 30)
            print(f"👤 Player   : {player_score}")
            print(f"💻 Computer : {computer_score}")
            print(f"🤝 Draws    : {draw_score}")

            play_again = input("\nPlay Again? (y/n): ").strip().lower()

            if play_again != "y":
                break

    elif choice == "2":

        print("\n" + "=" * 35)
        print("         SCOREBOARD")
        print("=" * 35)

        print(f"👤 Player Wins   : {player_score}")
        print(f"💻 Computer Wins : {computer_score}")
        print(f"🤝 Draws         : {draw_score}")

        print("=" * 35)

    elif choice == "3":

        print("\n" + "=" * 40)
        print("          FINAL SCORE")
        print("=" * 40)

        print(f"👤 Player Wins   : {player_score}")
        print(f"💻 Computer Wins : {computer_score}")
        print(f"🤝 Draws         : {draw_score}")

        print("\nThank you for playing Rock Paper Scissors!")
        print("Goodbye!")

        break

    else:
        print("Invalid choice. Please try again.")