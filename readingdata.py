#Lisa Pollock

def loadCompFile():
    # opens the file as an object called competitors in a readable format.
    try:
        competitors = open("competitors.txt", "r")
    except:
        print("This file does not exist: ")
        competitors = open("competitors.txt", "w")
        print("File successfully created")
        competitors.close()

    competitors = open("competitors.txt", "r")
    # creates a list called lst and extracts the lines in the file and inserts it into the list
    competitorslst = competitors.readlines()
    # closes the file
    competitors.close()

    #for loop to format the list
    for index in range(len(competitorslst)):
        # removes from the right side the "\n" which
        compStr = competitorslst[index].rstrip("\n")
        # splits the list using the ","
        compLst = compStr.split(",")
        # adds the row to the competitors list
        competitorslst[index] = compLst

    #returns the lst to the call
    return competitorslst

def loadEventFile():
    # opens the file as an object called events in a readable format.
    try:
        events = open("events.txt", "r")
    except:
        print("This file does not exist: ")
        events = open("events.txt", "w")
        print("File successfully created")
        events.close()

    events = open("events.txt", "r")
    # creates a list called eventslst and extracts the lines in the file and inserts it into the list
    eventlst = events.readlines()
    # closes the file
    events.close()

    # for loop to format the list
    for index in range(len(eventlst)):
        # removes from the right side the "\n" which
        eventStr = eventlst[index].rstrip("\n")
        # splits the list using the "\t"
        eventLst = eventStr.split("\t")
        # adds the row to the competitors list
        eventlst[index] = eventLst

    # returns the lst to the call
    return eventlst

def loadRecordsFile():
    # opens the file as an object called records in a readable format.
    try:
        records = open("results.txt", "r")
    except:
        print("This file does not exist: ")
        records = open("results.txt", "w")
        print("File successfully created")
        records.close()

    records = open("results.txt", "r")
    # creates a list called lst and extracts the lines in the file and inserts it into the list
    recordlst = records.readlines()
    # closes the file
    records.close()

    #for loop to format the list
    for index in range(len(recordlst)):
        # removes from the right side the "\n" which
        RecordsStr = recordlst[index].rstrip("\n")
        # splits the list using the ","
        RecordLst = RecordsStr.split(",")
        # adds the row to the competitors list
        recordlst[index] = RecordLst

    #returns the lst to the call
    return recordlst