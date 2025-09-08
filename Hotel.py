# Sky Hotel Restaurant Application

# Menu for the hotel
menu = {
    'Pizza': 450,
    'Pasta': 350,
    'Coffee': 250,
    'Vadapav': 100
}

print("🛎️ Welcome to Sky Hotel 🛎️")
print("\nHere's our menu:")

# Display the menu
for item, price in menu.items():
    print(f"{item}: ₹{price}")

order = {}  # Dictionary to hold user order

while True:
    print("\nWhat would you like to order? (Type 'done' to finish)")
    item = input("Enter item name: ").capitalize()

    if item == 'Done':
        break

    if item in menu:
        quantity = input(f"How many {item}s would you like? ")

        if quantity.isdigit():
            quantity = int(quantity)
            if item in order:
                order[item] += quantity
            else:
                order[item] = quantity
            print(f"{quantity} {item}(s) added to your order.")
        else:
            print("❌ Please enter a valid quantity (number).")
    else:
        print("❌ Sorry, that item is not on the menu.")

# Print the final bill
print("\n🧾 Your Final Bill 🧾")
total = 0
for item, quantity in order.items():
    price = menu[item] * quantity
    print(f"{item} x {quantity} = ₹{price}")
    total += price

print("---------------------------")
print(f"Total Bill: ₹{total}")
print("🙏 Thank you for visiting Sky Hotel! Have a great day! 🙏")
