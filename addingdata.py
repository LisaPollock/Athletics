#Lisa Pollock

import checks

def createNewCompetitor(comps):

    id = (len(comps) + 1)
    fname = input("Enter Forename: ")
    lname = input("Enter Surname: ")

    while not (fname.isascii() and lname.isascii()):
        print("Invalid Name")
        fname = input("Re-Enter Forename: ")
        lname = input("Re-Enter Surname: ")

    name = (lname.capitalize() + "_" + fname.capitalize())

    ageStr = input("Enter Age: ")
    while not ageStr.isnumeric():
        ageStr = input("Re-Enter Age: ")

    gender = input("Enter Gender (M/F): ")
    while gender[0].upper() != "M" and gender[0].upper() != "F":
        print("Invalid Gender")
        gender = input("Re-Enter Gender (M/F): ")

    while len(gender) > 1:
        gender = input("Please enter M or F: ")

    if gender[0].upper() == "F":
        gender = "female"
    else:
        gender = "male"

    if checks.checkcompexists(comps, name, ageStr):
        print("This user already exists as a Competitor")
        return comps

    newComp = [str(id), name, ageStr, gender]
    comps.append(newComp)
    fileobj = open("competitors.txt", "a")
    fileobj.write(str(id) + "," + name + "," + ageStr + "," + gender + "\n")
    fileobj.close()

    print("You have successfully added a Competitor")

    return comps

def createNewEvent(events):

    id = (len(events) + 100)
    Eventname = input("Enter Event name: ")

    while not (Eventname.isascii()):
        print("Invalid Event name: ")
        Eventname = input("Re-Enter Event name: ")

    name = (Eventname.capitalize())

    if checks.checkEventexists(events, name):
        print("This Event already exists")
        return events

    newEvent = [str(id), name]
    events.append(newEvent)
    addevent = open("events.txt", "a")
    addevent.write(str(id) + "\t" + name + "\n")
    addevent.close()

    print("You have successfully added a new event")
    return events

def addrecords(records, compnum, eventnum):
    confirm = "N"

    while confirm[0].upper() != "Y":
        swimmingTime = checks.swimming()
        cyclingTime = checks.cycling()
        runningTime = checks.running()

        confirm = input("Is this information correct? (Y/N): ")

        while confirm[0].upper() != "N" and confirm[0].upper() != "Y":
            print("Invalid Selection")
            confirm = input("Re-Enter Selection (Y/N): ")

    total = int(swimmingTime) + int(cyclingTime) + int(runningTime)

    newRecord = [str(compnum), str(eventnum), str(swimmingTime), str(cyclingTime), str(runningTime), str(total)]
    records.append(newRecord)
    addRecord = open("results.txt", "a")
    addRecord.write(str(compnum) + "," + str(eventnum) + "," + str(swimmingTime) + "," + str(cyclingTime) + "," + str(runningTime) + "," + str(total) + "\n")
    addRecord.close()