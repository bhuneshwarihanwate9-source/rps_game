
import random
# 1 rock
# -1 paper
# 0 scissors

comput = random.choice([-1, 0, 1])
youstr = input("Choose [ R = Rock, P = Paper, S = Scissor ]\nEnter your choice plz:")
choice = {"R":1, "P":-1, "S":0}
reverseDict = {1: "Rock", -1: "Paper", 0: "Scissor"}
you = choice[youstr]

print(f"You choose {reverseDict[you]}\n I choose {reverseDict[comput]}")

if (comput == you):
    print("It's a draw mate..!!")

else:
    if((comput - you) == -1 or ( comput - you) == 2 ):
        print("you Win!")
    else:
        print("You lose")

# else:
#     if (comput == -1 and you == 1):
#         print("You lose! try again.")
        
#     if (comput == 1 and you == -1):
#         print("You Win! Congrats!!")
        
#     if (comput == 0 and you == 1):
#         print("You Win! Congrats!!")
        
#     if (comput == 1 and you == 0):
#         print("You lose! try again.")
        
#     if (comput == -1 and you == 0):
#         print("You Win! Congrats!!")
        
#     if (comput == 0 and you == -1):
#         print("You lose! try again.")
#     else:
#         print("Something went wrong!")

