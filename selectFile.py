import os

def selectFile():
    """Validates and returns a user-selected file path."""
    
    #Receiving users file path
    user = input("Please enter your file path here: ")  

    #Checking if users file path exists
    file = os.path.isfile(user)

    #File path error handling
    while not file:
        print()
        print("File path does not exist.")
        print()
        user = input("Please enter an existing file path here: ")
        print()
        file = os.path.isfile(user)
    
    return user