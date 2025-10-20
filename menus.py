#Lisa Pollock

def main_menu():
    print("T R I\tT R A C K E R\n")
    print("1 Registration")
    print("2 Record Times")
    print("3 Generate Reports")
    print("4 Exit\n")

    choice = 0
    try:
        choice = int(input("Enter your choice: "))
    except:
        print("That is an invalid input, Please choose again: ")
        choice = 0

    return choice

def registration_menu():
    print("T R I\tT R A C K E R\n")
    print("1 Register a New Competitor")
    print("2 Register a New Event")
    print("3 Look up Competitor Number")
    print("4 Look up Event Number")
    print("5 Return to Main Menu\n")

    regchoice = 0

    try:
        regchoice = int(input("Enter your choice: "))
    except:
        print("That is an invalid input, Please choose again: ")
        regchoice = 0

    return regchoice

def generate_reports_menu():
    print("T R I\tT R A C K E R\n")
    print("1 Competitors Registered")
    print("2 Triathlon Events Registered")
    print("3 Event Results")
    print("4 Return to Main Menu\n")

    genchoice = 0

    try:
        genchoice = int(input("Enter your choice: "))
    except:
        print("That is an invalid input, Please choose again: ")
        genchoice = 0

    return genchoice