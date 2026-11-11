import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

Final_Password = []
for i in range(nr_letters):
    Random_Letter = random.choice(letters)
    Final_Password.append(Random_Letter)
    

for i in range(nr_symbols):
    Random_Symbol = random.choice(symbols)
    Final_Password.append(Random_Symbol)


for i in range(nr_numbers):
    Random_Number = random.choice(numbers)
    Final_Password.append(Random_Number)



random.shuffle(Final_Password)


Jumbled_pass = ''
for i in Final_Password:
    Jumbled_pass += i
print("Your final Strong Password is " + Jumbled_pass)
