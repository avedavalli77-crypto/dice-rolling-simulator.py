import random

def dice_roll():
    """Generates a random integer between 1 and 6."""
    return random.randint(1, 6) #

def dice_simulator():
    print("🎲 Welcome to the Dice Rolling Simulator! 🎲") #
    print("Type 'yes' to roll the dice or 'no' to quit.") #

    while True:
        ask_user = input("Your input: ").lower().strip() #

        if ask_user == "yes" or ask_user == "y": #
            print("Rolling the die...")
            result = dice_roll()
            print(f"👉 You rolled: {result}") #
            # Optional: Add ASCII art here if desired
        elif ask_user == "no" or ask_user == "n":
            print("Thanks for playing! Goodbye! 👋")
            break
        else:
            print("❌ Please type 'yes' to roll the dice or 'no' to quit.")

if __name__ == "__main__":
    dice_simulator()
