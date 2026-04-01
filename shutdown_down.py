def shutdown(answer):
    if answer == "Yes":
        print("SHUTTING DOWN")
    if answer == "No":
        print("ABORT SHUTDOWN")
    else:
        print("Sorry")
answer=str(input("Do you want your computer to be shutdown. Yes or No.: "))
shutdown(answer)