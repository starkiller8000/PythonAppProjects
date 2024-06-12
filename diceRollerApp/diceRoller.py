import random
DICE_ART = {
    1: (
        "┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘",
    ),
    2: (
        "┌─────────┐",
        "│  ●      │",
        "│         │",
        "│      ●  │",
        "└─────────┘",
    ),
    3: (
        "┌─────────┐",
        "│  ●      │",
        "│    ●    │",
        "│      ●  │",
        "└─────────┘",
    ),
    4: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│         │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
    5: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│    ●    │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
    6: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
}
DIE_HEIGHT = len(DICE_ART[1])
DIE_WIDTH = len(DICE_ART[1][0])
DIE_FACE_SEPARATOR = " "

def parseInput(inputString):
    if inputString.strip() in {"1", "2", "3", "4", "5", "6"}:
        return int(inputString)
    else:
        print("Please enter a number from 1 to 6.")
        raise SystemExit(1)
    
def rollDice(numDice):
    rollResults = []
    for _ in range(numDice):
        roll = random.randint(1, 6)
        rollResults.append(roll)
    return rollResults

def getDiceFace(diceValues):
    diceFaces = []
    for value in diceValues:
        diceFaces.append(DICE_ART[value])
    return diceFaces
def generateDiceFacesRow(diceFaces):
    diceFacesRows = []
    for rowIdx in range(DIE_HEIGHT):
        rowComponents = []
        for die in diceFaces:
            rowComponents.append(die[rowIdx])
        rowString = DIE_FACE_SEPARATOR.join(rowComponents)
        diceFacesRows.append(rowString)
    # Generating a list containing the dice faces rows
    return diceFacesRows

def generateDiceFacesDiagram(diceValues):
    
    diceFaces = getDiceFace(diceValues)
    diceFacesRows = generateDiceFacesRow(diceFaces)
    
    width = len(diceFacesRows[0])
    diagramHeader = " RESULT ".center(width, "~")

    diceFacesDiagram = "\n".join([diagramHeader] + diceFacesRows)
    return diceFacesDiagram

# Get and validate user's input
numDiceInput = input("How many dice do you want to roll? [1-6] ")
numDice = parseInput(numDiceInput)
# Roll the dice
rollResults = rollDice(numDice)
print(rollResults)
# Generate diagram 
diceFaceDiagram = generateDiceFacesDiagram(rollResults)
# Display diagram
print(f"\n{diceFaceDiagram}")