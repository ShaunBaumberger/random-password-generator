import random

# lists of accepted letters, numbers and symbols
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

#Easy version (password in sequence: letters then symbols then numbers)
# start with an empty password
password = ""

# add a for loop for letters
for letter in range(nr_letters):
    password += random.choice(letters)

# add a for loop for symbols
for symbol in range(nr_symbols):
    password += random.choice(symbols)

# add a for loop for numbers
for number in range(nr_numbers):
    password += random.choice(numbers)
print(f"Your easy password is: {password}")

# Hard version (shuffled password)
# Start with an empty password, but this time as a list
password_list = []

# Append letters, symbols and numbers to that list
for letter in range(nr_letters):
    password_list.append(random.choice(letters))
for symbol in range(nr_symbols):
    password_list.append(random.choice(symbols))
for number in range(nr_numbers):
    password_list.append(random.choice(numbers))

# Shuffle the list
random.shuffle(password_list)

# Turn the list into a string using join
password = "".join(password_list)
print(f"Your hard password is: {password}")
