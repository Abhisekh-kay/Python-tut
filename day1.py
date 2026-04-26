print("\n\nWelcome to the Quiz :)")

status = input("\nWould you like to take a quiz? (Y/N)\n")
if status.upper() != "Y":
    quit()

count = 0
question = input("\nWhat is the full form of CPU?\n")
if question.lower() == "central processing unit":
    count = count + 1
question = input("What is the full form of GPU?\n")
if question.lower() == "graphical processing unit":
    count = count + 1
question = input("What is the full form of PSU?\n")
if question.lower() == "power supply unit":
    count = count + 1

print(f'You have {count} questions right out of 3 or {count/3:.0%}')