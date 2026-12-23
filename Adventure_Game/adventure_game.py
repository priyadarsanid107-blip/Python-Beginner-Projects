name=input("type your name: ")
print("welcome",name,"to this adventure.")
answer=input("you are on a dirt road , it has come to an end and you can go left or right?which way you would like to go? ")
if answer== "left":
    answer=input("you come to a river,you can walk around it or swim across? type walk to walk around and swim to swim across: ")
    if answer== "swim":
        print("you swim across and you were eaten by an alligator")
    elif answer== "walk":
        print("you walked for many miles , ran out of water and you left the game.")
    else:
        print("not a valid option,you losee!!!")
elif answer == "right":
    answer= input("you come to a bridge, it looks wobbly,do you want to cross it or head back(cross/back)? ")
    if answer == "back":
        print("you go back and loseee!")
    elif answer == "cross":
        answer = input("you cross the bridge and meet a stranger. do want to talk to him (yes/no)? ")
        if answer == "yes":
            print("you talk to the stranger and they give you gold and you WIN!!!")
        elif answer == "no":
            print("you ignore the stranger and they are offended and you lose!!!!")
        else:
            print("not a valid option. you lose.")
else:
    print("not a valid option and you lose.")
print("Thank you for trying ",name )