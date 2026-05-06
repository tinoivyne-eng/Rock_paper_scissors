
import random

choices=["rock","paper","scissors"]




comp_choice=random.choice(choices)

user=input("Enter rock, paper, or scissors: ")

print(f"You chose: {user}")
print(f"Computer chose: {comp_choice}")

if comp_choice == user:
    print("draw")


# choices on rock and paper


elif comp_choice == "rock" and user == "paper":
    print("You win")
elif user == "paper" and comp_choice == "rock":
    print("You win")
   

elif comp_choice == "paper" and user == "rock":
    print("You lose")
elif user == "rock" and comp_choice == "paper":
    print("You lose")
  

# choices on rock and scissors

elif comp_choice == "scissors" and user == "rock":
    print("You win")
elif user == "rock" and comp_choice == "scissors":
    print("You win")
    


elif comp_choice == "rock" and user == "scissors":
    print("You lose")
elif user == "scissors" and comp_choice == "rock":
    print("You lose")
    

# choices on paper and scissors

elif comp_choice == "paper" and user == "scissors":
    print("You win")
elif user == "scissors" and comp_choice == "paper":
    print("You win")
    

elif comp_choice == "scissors" and user == "paper":
    print("You lose")
elif user == "paper" and comp_choice == "scissors":
    print("You lose")

else:
    print("Invalid")
    