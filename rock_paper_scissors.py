import random
print("---Rock Paper Scissors Game---")
choices=("rock","paper","scissors")
user_choice=input("Enter rock,paper, or scissors:").lower()
computer_choice=random.choice(choices)
print("computer choice:",computer_choice)
if user_choice  not in choices:
    print("Invalid choice!")
elif user_choice==computer_choice:
    print("It is Tie!")
elif(
    (user_choice=="rock" and computer_choice=="scissors")
    or(user_choice=="paper" and computer_choice=="rock")
    or(user_choice=="scissors" and computer_choice=="paper")
):
    print("You Win!")
else:
    print("Computer Wins!")

