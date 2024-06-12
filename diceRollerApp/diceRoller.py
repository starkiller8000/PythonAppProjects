def parseInput(inputString):
    if inputString.strip() in {"1", "2", "3", "4", "5", "6"}:
        return int(inputString)
    else:
        print("Please enter a number from 1 to 6.")
        raise SystemExit(1)
    
# Get and validate user's input
numDiceInput = input("How many dice do you want to roll? [1-6] ")
numDice = parseInput(numDiceInput)
