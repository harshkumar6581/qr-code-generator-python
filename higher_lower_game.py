import random

data = [
    {"name": "Instagram", "follower_count": 346, "description": "Social media platform", "country": "United States"},
    {"name": "Cristiano Ronaldo", "follower_count": 215, "description": "Footballer", "country": "Portugal"},
    {"name": "Ariana Grande", "follower_count": 183, "description": "Musician and actress", "country": "United States"},
    {"name": "Dwayne Johnson", "follower_count": 181, "description": "Actor and former wrestler", "country": "United States"},
    {"name": "Taylor Swift", "follower_count": 169, "description": "Musician", "country": "United States"},
    {"name": "Selena Gomez", "follower_count": 160, "description": "Musician and actress", "country": "United States"},
    {"name": "Lionel Messi", "follower_count": 155, "description": "Footballer", "country": "Argentina"},
    {"name": "Kim Kardashian", "follower_count": 150, "description": "Media personality", "country": "United States"},
    {"name": "Virat Kohli", "follower_count": 140, "description": "Cricketer", "country": "India"},
    {"name": "Beyonce", "follower_count": 120, "description": "Musician", "country": "United States"},
    {"name": "Shakira", "follower_count": 115, "description": "Musician", "country": "Colombia"},
    {"name": "Neymar", "follower_count": 110, "description": "Footballer", "country": "Brazil"},
    {"name": "Justin Bieber", "follower_count": 105, "description": "Musician", "country": "Canada"},
    {"name": "Kylie Jenner", "follower_count": 100, "description": "Media personality", "country": "United States"},
    {"name": "Billie Eilish", "follower_count": 95, "description": "Musician", "country": "United States"}
]


def get_random_account():
    return random.choice(data)


def display_account(account, label):
    print(f"\n{label}: {account['name']}")
    print(f"Description: {account['description']}")
    print(f"Country: {account['country']}")


def check_answer(user_choice, account_a, account_b):
    followers_a = account_a["follower_count"]
    followers_b = account_b["follower_count"]

    if followers_a > followers_b:
        return user_choice == "A"
    elif followers_b > followers_a:
        return user_choice == "B"
    else:
        return False


def play_game():
    score = 0

    account_a = get_random_account()
    account_b = get_random_account()

    while account_a == account_b:
        account_b = get_random_account()

    while True:
        print("\n" + "=" * 60)
        print("                 HIGHER - LOWER")
        print("=" * 60)

        display_account(account_a, "A")

        print("\n" + " " * 25 + "VS")

        display_account(account_b, "B")

        print("\n" + "-" * 60)
        print(f"Current Score: {score}")
        print("-" * 60)

        print("\nWhich account has more followers?")
        print("A - Account A")
        print("B - Account B")

        user_choice = input("\nYour choice: ").strip().upper()

        if user_choice not in ["A", "B"]:
            print("\nInvalid input! Please enter A or B.")
            continue

        if check_answer(user_choice, account_a, account_b):
            score += 1

            print("\nCorrect! 🎉")
            print(f"Your score is now: {score}")

            if account_a["follower_count"] > account_b["follower_count"]:
                account_a = account_a
            else:
                account_a = account_b

            account_b = get_random_account()

            while account_a == account_b:
                account_b = get_random_account()

        else:
            if account_a["follower_count"] > account_b["follower_count"]:
                correct_account = account_a
            else:
                correct_account = account_b

            print("\n" + "=" * 60)
            print("                    GAME OVER")
            print("=" * 60)

            print(f"\nCorrect answer: {correct_account['name']}")
            print(f"Followers: {correct_account['follower_count']} million")
            print(f"\nFinal Score: {score}")

            break


def main():
    print("\n" + "=" * 60)
    print("          🎮 WELCOME TO HIGHER - LOWER 🎮")
    print("=" * 60)

    while True:
        start = input("\nDo you want to play? (Y/N): ").strip().upper()

        if start == "Y":
            play_game()

            again = input(
                "\nDo you want to play again? (Y/N): "
            ).strip().upper()

            if again != "Y":
                print("\nThanks for playing! 👋")
                break

        elif start == "N":
            print("\nThanks for playing! 👋")
            break

        else:
            print("\nInvalid input! Please enter Y or N.")


if __name__ == "__main__":
    main()