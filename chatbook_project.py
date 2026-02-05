# initiate the class
class chatbook:
    
    # defining a static variable outside the attributes
    __user_id = 0  
    
    # defining the attributes of the class
    def __init__(self):
        self.id = chatbook.__user_id   # Accessing the static variable using class
        chatbook.__user_id += 1        # Condition to the above static varible (now attribute)  
        self.__name = 'Default User'   # This attribute is hidden - ENCAPSULATION
        self.username = ''
        self.password = ''
        self.loggedIn = False
        #self.menu()                   # calling the function in the constructor 

    # defining the getter function
    def get_name(self):
        return self.__name

    # defining the setter function
    def set_name(self, value):
        self.__name = value

    # defining a method
    def menu(self):
        user_input = input("""Welcome to ChatBook! How would you like to proceed?
                    1. Press 1 to Sign_Up
                    2. Press 2 to Sign_In
                    3. Press 3 to Write a Post
                    4. Press 4 to Message a Friend
                    5. Press any other key to EXIT.
                           -> """)
    
    # conditions and logic of the above method    
        if user_input == "1":
            self.signup()                  # calling of function(condition) 1
        elif user_input == "2":
            self.signin()                  # calling of function(condition) 2 
        elif user_input == "3":
            self.post()                    # calling of function(condition) 3
        elif user_input == "4":
            self.message()                 # calling of function(condition) 4
        else:
            exit()

    # Condition 1 logic building
    def signup(self):
        email = input("Enter your Email Here: ")
        pwd = input("Make your Password Here: ")
        self.username = email
        self.password = pwd
        print("You have signed up successfully!!")
        print("\n")
        self.menu()

    # Condition 2 logic building
    def signin(self):
        if self.username == '' and self.password == '' :
            print("Please sign up using 1")
        else:
            uname = input("Enter your Username here: ")
            pwd_1 = input("Enter Your Password here: ")
            
            if self.username == uname and self.password == pwd_1:
                print("You have signed In successfully!!")
                self.loggedIn = True
            else:
                print("Please input correct credentials")
        print("\n")
        self.menu()

    # Condition 3 logic building
    def post(self):
        if self.loggedIn == True:
            txt = input("Write Your input here: ")
            print(f"Following content has been posted")
        else:
            print("First go to steps 1 and 2")
        print("\n")
        self.menu()

    # Condition 4 logic building
    def message(self):
        if self.loggedIn == True:
            msg = input("Write you message here: ")
            frd = input("To whome you want to send the message: ")
            print(f"Congratulations, your message has be delivered to {frd}")
        else:
            print("First go to steps 1 and 2")
        print("\n")
        self.menu()    
    
# creation of an object
obJ = chatbook()                          