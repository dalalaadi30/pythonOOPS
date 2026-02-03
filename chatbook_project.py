# initiate the class
class chatbook:
    # defining the attributes of the class
    def __init__(self):
        self.username = ''
        self.password = ''
        self.loggedin = False
        self.menu()                   # calling the function in the constructor 

    # defining a method
    def menu(self):
        user_input = input("""Welcome to ChatBook! How would you like to proceed?
                    1. Press 1 to Sign_Up
                    2. Press 2 to Sign_In
                    3. Press 3 to Write a Post
                    4. Press 4 to Message a Friend
                    5. Press any other key to EXIT.
                           -> """)
        
        if user_input == "1":
            pass
        elif user_input == "2":
            pass
        elif user_input == "3":
            pass
        elif user_input == "4":
            pass
        else:
            exit()

# creation of an object
obJ = chatbook()            

                           