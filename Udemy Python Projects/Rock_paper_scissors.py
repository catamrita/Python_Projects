import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
your_choice = input("What do you chose? Type 0 for Rock, 1 for Paper, and 2 for Scissors.")
if your_choice == '0':
    print("rock")
    print(rock)
elif your_choice == '1':
    print("paper")
    print(paper)
elif your_choice == '2':
    print("scissors")
    print(scissors)
computer_choice = random.randint(0,2)
print("Computer Choice" )
if computer_choice == 0:
    print("rock")
    print(rock)
elif computer_choice == 1:
    print("paper")
    print(paper)
elif computer_choice == 2:
    print("scissors")
    print(scissors)

your_choice=int(your_choice)

if your_choice == computer_choice:
    print("Draw")

if your_choice == 0:
        if computer_choice == 2:
            print("You Win! Rock breaks scissors")
        elif computer_choice == 1:
            print("Computer Wins! Paper covers rock")

elif your_choice == 1:
    if computer_choice == 2:
        print("Computer Wins! Scissors cuts paper")
    elif computer_choice == 0:
        print("You Win! Paper covers rock")

elif your_choice == 2:
    if computer_choice == 0:
        print("Computer Wins! Rock breaks scissors")
    elif computer_choice == 1:
        print("You Win! Scissors cuts paper")