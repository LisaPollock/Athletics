#Lisa Pollock

import addingdata
import checks
import menus
import readingdata

# defines the main function
def main():
    choice = 0
    #while loop for program
    while choice != 4:
        choice = menus.main_menu()
        #if elif statement for menus
        if choice == 1:
            regchoice = menus.registration_menu()
            regchoice = int(regchoice)
            # nested if statement for menus
            if regchoice == 1:
                # loads competitors file
                competitors = readingdata.loadCompFile()
                #adds new competitor
                addingdata.createNewCompetitor(competitors)
                # prompt to add a new user
                option = input("Would you like to add a new Competitor (Y/N): ")
                # While loop to check input
                while option[0].upper() != "N" and option[0].upper() != "Y":
                    print("Invalid Selection")
                    option = input("Re-Enter Selection (Y/N): ")
                    #While loop to keep adding user until you say no
                while option.upper() != "N":
                    competitors = readingdata.loadCompFile()
                    addingdata.createNewCompetitor(competitors)
                    option = input("Would you like to add a new Competitor (Y/N): ")
                    #while loop to check input
                    while option[0].upper() != "N" and option[0].upper() != "Y":
                        print("Invalid Selection")
                        option = input("Re-Enter Selection (Y/N): ")
            elif regchoice == 2:
                # loads events file
                events = readingdata.loadEventFile()
                addingdata.createNewEvent(events)
                # prompt to add a new event
                option = input("Would you like to add a new Event (Y/N): ")
                # While loop to check input
                while option[0].upper() != "Y" and option[0].upper() != "N":
                    print("Invalid Selection")
                    option = input("Re-Enter Selection (Y/N): ")
                while option.upper() != "N":
                    events = readingdata.loadEventFile()
                    addingdata.createNewEvent(events)
                    option = input("Would you like to add a new Event (Y/N): ")
                    # While loop to check input
                    while option[0].upper() != "N" and option[0].upper() != "Y":
                        print("Invalid Selection")
                        option = input("Re-Enter Selection (Y/N): ")
            elif regchoice == 3:
                option = "Y"
                while option.upper() != "N":
                    lst = readingdata.loadCompFile()
                    fname = input("Enter Forename: ")
                    lname = input("Enter Surname: ")
                    while not (fname.isascii() and lname.isascii()):
                        print("Invalid input")
                        fname = input("Re-Enter Forename: ")
                        lname = input("Re-Enter Surname: ")
                    name = (lname.capitalize() + "_" + fname.capitalize())
                    checks.compnumberlookup(lst, name)
                    option = input("Would you like to look up another Competitor Number (Y/N): ")
                    # While loop to check input
                    while option[0].upper() != "N" and option[0].upper() != "Y":
                        print("Invalid Selection")
                        option = input("Re-Enter Selection (Y/N): ")
            elif regchoice == 4:
                option = "Y"
                while option.upper() != "N":
                    lst = readingdata.loadEventFile()
                    Eventname = input("Enter Event Name: ")
                    # While loop to check input
                    while not (Eventname.isascii()):
                        print("Invalid input")
                        Eventname = input("Re-Enter Event name: ")
                    Eventnumber = checks.eventnumberlookup(lst, Eventname)
                    print("This Event", Eventnumber)
                    option = input("Would you like to look up another Event Number (Y/N): ")
                    # While loop to check input
                    while option[0].upper() != "N" and option[0].upper() != "Y":
                        print("Invalid Selection")
                        option = input("Re-Enter Selection (Y/N): ")
            elif regchoice == 5:
                print("Thank you for using the triathlon system, Goodbye")
            else:
                print("That is an invalid input, Please choose again: ")
        elif choice == 2:
            option = "Y"
            # While loop to check input
            while option.upper() != "N":
                records = readingdata.loadRecordsFile()
                complist = readingdata.loadCompFile()
                eventlist = readingdata.loadEventFile()
                compnum = input("Enter Competitor Number: ")
                # While loop to check input
                while not (compnum.isnumeric()):
                    print("Invalid input: ")
                    compnum = input("Enter Competitor Number: ")
                checkcomp = checks.checkCompNumexists(complist, compnum)
                eventnum = input("Enter Event Number: ")
                # While loop to check input
                while not (eventnum.isnumeric()):
                    print("Invalid input: ")
                    eventnum = input("Enter Event Number: ")
                checkevent = checks.checkEventNumexists(eventlist, eventnum)
                if checkcomp == True and checkevent == True:
                    print("This user is registered for this event")
                    addingdata.addrecords(records, compnum, eventnum)
                else:
                    print("This user is not registered for this event")
                option = input("Would you like to enter another result? (Y/N): ")
                # While loop to check input
                while option[0].upper() != "N" and option[0].upper() != "Y":
                    print("Invalid Selection")
                    option = input("Re-Enter Selection (Y/N): ")
        elif choice == 3:
            genchoice = menus.generate_reports_menu()
            genchoice = int(genchoice)
            if genchoice == 1:
                option = "Y"
                while option.upper() != "N":
                    resultlist = readingdata.loadRecordsFile()
                    competitorlist = readingdata.loadCompFile()
                    selection = input("Please enter Event number: ")
                    # While loop to check input
                    while not (selection.isdigit()):
                        print("Invalid input: ")
                        selection = input("Re-Enter Event number: ")
                    selection = str(selection)
                    i = 0
                    print("The competitors in this event are: ")
                    while i in range(0, len(resultlist)):
                        for row in resultlist:
                            i += 1
                            if selection in row:
                                event = row[0]
                                for row in competitorlist:
                                    if event in row:
                                        competitors = row[1].split("_")
                                        lname = competitors[0].capitalize()
                                        fname = competitors[1].capitalize()
                                        print(fname + " " + lname)
                    option = input("Would you like to enter another result? (Y/N): ")
                    # While loop to check input
                    while option[0].upper() != "N" and option[0].upper() != "Y":
                        print("Invalid Selection")
                        option = input("Re-Enter Selection (Y/N): ")
            elif genchoice == 2:
                events = readingdata.loadEventFile()
                eventslist = []
                for row in events:
                    eventslist.append(row[1])
                    #sorts the list alphabetically
                    eventslist.sort()
                print("The registered events are:")
                print("**************************")
                i = 0
                while i in range(0, len(eventslist)):
                    for element in eventslist:
                        print(element)
                        i += 1
            elif genchoice == 3:
                option = "Y"
                while option.upper() != "N":
                    resultlist = readingdata.loadRecordsFile()
                    competitorlist = readingdata.loadCompFile()
                    eventlist = readingdata.loadEventFile()
                    selection = input("Please enter event number: ")
                    # While loop to check input
                    while not (selection.isdigit()):
                        print("Invalid input: ")
                        selection = input("Re-Enter Event number: ")
                    selection = str(selection)
                    i = 0
                    genders = []
                    count = 0
                    counter = 0
                    place = []
                    for i in range(0, len(resultlist)):
                        for row in eventlist:
                            if selection not in row:
                                count = 0
                            elif selection in row:
                                eventname = row[1]
                                counter = 1
                    # if the counter is 0 then the event is not registered
                    if counter == 0:
                        print("This event is not registered")
                        option = "N"
                    # if the counter is greater than or equal to 1 then the event is registered and enters for loop
                    elif counter >= 1:
                        print("The event name is", eventname)
                        # sorts results numerically
                        sortedresults = sorted(resultlist, key=lambda tup: int(tup[5]))
                        # for loop to check each row in the sorted list
                        for row in sortedresults:
                            i += 1
                            # checks if the selected event is in the row
                            if selection in row:
                                # adds the competitors number to list
                                compnum = row[0]
                                place.append(row[5])
                                # searches each row for the competitors number
                                for row in competitorlist:
                                    if compnum in row[0]:
                                        genders.append(row[3])
                                        competitors = row[1].split("_")
                                        lname = competitors[0].capitalize()
                                        fname = competitors[1].capitalize()
                                        print(fname + " " + lname)
                    # counts males and females
                    males = genders.count("male")
                    females = genders.count("female")
                    length = len(genders)
                    # returns male/female percentage
                    if males != 0 or females != 0:
                        malepercentage = (100/length) * males
                        malepercentage = int(malepercentage)
                        femalepercentage = (100/length) * females
                        femalepercentage = int(femalepercentage)
                        print(malepercentage, "%", "Male / ", femalepercentage, "%", "Female")
                    option = input("Would you like to view another result? (Y/N): ")
                    # While loop to check input
                    while option[0].upper() != "N" and option[0].upper() != "Y":
                        print("Invalid Selection")
                        option = input("Re-Enter Selection (Y/N): ")
            else:
                # invalid input output
                print("That is an invalid input, Please choose again: ")
                genchoice = menus.generate_reports_menu()
        elif choice == 4:
            # thank you message
            print("Thank you for using the triathlon system, Goodbye")
        else:
            # invalid input output
            print("That is an invalid input, Please choose again: ")
main()