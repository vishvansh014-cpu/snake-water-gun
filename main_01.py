youstr = str(input("Enter a number:  "))
youdic = {
     "s": 1,
     "w" :-1,
     "g": 0,
}
you = youdic[youstr]
import random
random_number =random.choice([0,1,-1]) 
computer = random_number
print (computer, end =" ")
info = {
    -1:"water",
    0:"gun",
    1:"snake",
}
print(f"computer choose {info[computer]}")

detail = {
    "s" : "snake", 
    "w": "water",
    "g": "gun,"}
print(f"you choose { detail[youstr]}")


if(computer == you):
    print("tie")

elif (computer == -1 and you == 1 ):  #substraction is -2
    print("you Win!")

elif (computer == -1 and you == 0): #substraction is -1
    print("you LOSE")

elif (computer == 0 and you == -1): #substraction is 1
    print("you win")

elif (computer == 0 and you == 1): #substraction is -1
    print("you lose")

elif (computer == 1 and you == -1): #substraction is 2
    print("you lose")

elif (computer == 1 and you == 0): #substraction is 1
    print("you win")

# or we can return as 
# if (computer - you == 1 or (computer - you) == -2 )
#     print("you win")   
#else:
     #print(you lose)
else:
    print("something went wrong")    