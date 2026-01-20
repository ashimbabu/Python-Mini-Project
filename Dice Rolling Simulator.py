import random

print("===== Dice Rolling Simulator =====")

while True:
    choice = input("Roll the dice? (yes/no): ").lower()

    if choice == "yes":
        dice_value = random.randint(1, 6)
        print("Dice rolled:", dice_value)

    elif choice == "no":
        print("Exiting Dice Simulator. Goodbye!")
        break

    else:
        print("Invalid choice. Please type 'yes' or 'no'.")
