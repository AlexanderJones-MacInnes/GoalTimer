import datetime
from datetime import *

userInput = input("Enter you goal with a deadline seperated by a colon.\nExample (Study:12.21.2012)\n")
inputList = userInput.split(":")

goal = inputList[0]
deadline = inputList[1]

deadlineDate = datetime.strptime(inputList[1], "%m.%d.%Y")
todayDate = datetime.today()
timeRemaining = (deadlineDate.day - todayDate.day)

if timeRemaining >= 0:
    if timeRemaining == 1:
        print(f"You have {timeRemaining} day to {inputList[0]}.")
    else:
        print(f"You have {timeRemaining} days to {inputList[0]}.")
else:
    if timeRemaining == -1:
        print(f"You were supposed to {inputList[0]} {timeRemaining * -1} day ago!")
    else:
        print(f"You were supposed to {inputList[0]} {timeRemaining * -1} days ago!")
