import re, random
from colorama import Fore, init

# Initialize colorama (autoreset ensures each print resets after use)
init(autoreset=True)

# Food & joke data
foods = {
    "snacks": ["Popcorn", "Nachos", "French Fries"],
    "desserts": ["Ice Cream", "Brownie", "Cheesecake"],
    "meals": ["Pizza", "Burger", "Pasta"]
}

food_jokes = [
    "Why did the tomato turn red? Because it saw the salad dressing!",
    "What kind of room has no doors? A mushroom!",
    "Why don't eggs tell jokes? They'd crack each other up!"
]


# Helper function to normalize user input (remove extra spaces, make lowercase)
def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

# Provide food recommendations (recursive if user rejects suggestions)
def recommend_food():
    print(Fore.CYAN + "FoodBot: Snacks, desserts, or meals?")
    choice = normalize_input(input(Fore.YELLOW + "You: "))
    

    if choice in foods:
        suggestion = random.choice(foods[choice])

        print(Fore.GREEN + f"FoodBot: You should try {suggestion}!")
        print(Fore.CYAN + "FoodBot: Does that sound tasty? (yes/no)")

        answer = normalize_input(input(Fore.YELLOW + "You: "))

        if answer == "yes":
            print(Fore.GREEN + f"FoodBot: Great choice! Enjoy your {suggestion}!")
        elif answer == "no":
            print(Fore.RED + "FoodBot: Let me suggest something else.")
            recommend_food()
        else:
            print(Fore.RED + "FoodBot: I'll try another recommendation.")
            recommend_food()
    else:
        print(Fore.RED + "FoodBot: I don't recognize that category.")
        recommend_food()

# Offer cooking tips based on user's selected dish
def cooking_tips():
    print(Fore.CYAN + "FoodBot: What dish are you making?")
    dish = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f"FoodBot: Cooking tips for {dish}:")
    print(Fore.GREEN + "- Read the recipe before starting.")
    print(Fore.GREEN + "- Prepare ingredients in advance.")
    print(Fore.GREEN + "- Taste and adjust seasoning.")


# Tell a random joke
def tell_joke():
    print(Fore.YELLOW + f"FoodBot: {random.choice(food_jokes)}")


# Display help menu
def show_help():
    print(Fore.MAGENTA + "\nI can:")
    print(Fore.GREEN + "- Recommend food (say 'recommend')")
    print(Fore.GREEN + "- Give cooking tips (say 'cooking')")
    print(Fore.GREEN + "- Tell a food joke (say 'joke')")
    print(Fore.CYAN + "Type 'exit' or 'bye' to quit.\n")

# Main chat loop
def chat():
    print(Fore.CYAN + "Hello! I'm FoodBot 🍔")
    name = input(Fore.YELLOW + "What's your name? ")

    print(Fore.GREEN + f"Welcome, {name}!")

    show_help()

    while True:
        user_input = normalize_input(input(Fore.YELLOW + f"{name}: "))

        if "recommend" in user_input:
            recommend_food()
        elif "cook" in user_input or "cooking" in user_input:
            cooking_tips()
        elif "joke" in user_input:
            tell_joke()
        elif "help" in user_input:
            show_help()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "FoodBot: Have a delicious day! Goodbye!")
            break
        else:
            print(Fore.RED + "FoodBot: Sorry, I didn't understand that.")

# Run the chatbot
if __name__ == "__main__":
    chat()
