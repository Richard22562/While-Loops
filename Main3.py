print("Welcome to the UI")
Running=True
while Running:
    print("\n----------Main Menu-------------\n")
    print("1.Say Hello\n2.Show Info\n3.Exit")
    Choice=int(input("Enter your choice:"))
    if Choice==1:
        print("Hello There")
    elif Choice==2:
        print("This is a loop")
    elif Choice==3:
        print("Goodbye")
        Running=False
    else:
        print("Invalid Choice")