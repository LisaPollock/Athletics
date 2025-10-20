#Lisa Pollock

def swimming():
    swimmingTime = -1
    while swimmingTime < 0 or swimmingTime > 60:
        try:
            swimmingTime = int(input("Enter Swimming result between 0 and 60: "))
        except:
            swimmingTime = -1

        if swimmingTime < 0 or swimmingTime > 60:
            print("That is an invalid input, Please enter result again: ")

    return swimmingTime


def cycling():
    cyclingTime = -1
    while cyclingTime < 0 or cyclingTime > 120:
        try:
            cyclingTime = int(input("Enter Cycling result between 0 and 120: "))
        except:
            cyclingTime = -1

        if cyclingTime < 0 or cyclingTime > 120:
            print("That is an invalid input, Please enter result again: ")

    return cyclingTime


def running():
    runningTime = -1
    while runningTime < 0 or runningTime > 90:
        try:
            runningTime = int(input("Enter Running result between 0 and 90: "))
        except:
            runningTime = -1

        if runningTime < 0 or runningTime > 90:
            print("That is an invalid input, Please enter result again: ")

    return runningTime


def compnumberlookup(lst, name):
    for row in lst:
        if name in row:
            if name == row[1]:
                print("This user has competitor number " + row[0])
                return

    print("There is no competitor with that Competitor Number")
    return

def eventnumberlookup(lst, name):
    for row in lst:
        if name.upper() in row[1].upper():
            return "has event number " + (row[0])

    return "is not registered"


def checkcompexists(lst, name, age):
    for row in lst:
        if name in row and age in row:
            return True

    return False


def checkEventexists(lst, name):
    for row in lst:
        if name in row:
            return True

    return False


def checkCompNumexists(lst, compnum):
    for row in lst:
        if compnum in row:
            return True

    return False


def checkEventNumexists(lst, eventnum):
    for row in lst:
        if eventnum in row:
            return True

    return
