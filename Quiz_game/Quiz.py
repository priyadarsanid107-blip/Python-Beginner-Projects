print("welcome to my computer quiz! ")
playing= input("Do you wanna play? ")
if playing.lower()!="yes":
    quit()
print("okay! Let's play: ")
score=0
answer=input("What does CPU stands for? ")
if answer.lower() == "central processing unit":
    print("correct!")
    score+=1
else:
    print("Incorrect!")
answer=input("what is an error or flaw in computer program called? ")
if answer.lower()== "bug":
    print("correct!")
    score+=1
else:
    print("incorrect!")
answer=input("which programming languange is primarily used to build the structure of web pages? ")
if answer.lower()== "html":
    print("correct!")
    score+=1
else:
    print("incorrect!")
answer=input("what is smallest and most basic unit of digital information? ")
if answer.lower()== "bit":
    print("correct!")
    score+=1
else:
    print("incorrect!")
answer=input("which type of computer memory is temporary and loses all its data when the computer is turned off? ")
if answer.lower()== "ram":
    print("correct!")
    score+=1
else:
    print("incorrect!")
answer=input("what is the main circuit board inside a computer that connects all the parts together? ")
if answer.lower()== "motherboard":
    print("correct!")
    score+=1
else:
    print("incorrect!")
answer=input('in computer science , what data type can only hold the values "true" or "false"?')
if answer.lower()== "boolean":
    print("correct!")
    score+=1
else:
    print("incorrect!")
answer=input("what does HTTP stand for at the beginning of a website URL? ")
if answer.lower()== "hypertext transfer protocol":
    print("correct!")
    score+=1
else:
    print("incorrect!")
answer=input("what does the acronym AI stand for? ")
if answer.lower()== "artificial intelligence":
    print("correct!")
    score+=1
else:
    print("incorrect!")
answer=input("what is teh general term of softwrare designed to harm or trick your computer? ")
if answer.lower()== "malware":
    print("correct!")
    score+=1
else:
    print("incorrect!")
print("you got"+ str(score) + "questions correct!")
print("you got"+ str((score/10)*100) + "%"+"!")



