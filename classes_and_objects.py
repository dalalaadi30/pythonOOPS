# initiate the class
class employee:
    # defining the magic method aka constructor
    def __init__(self):
        self.id = 123                       # data attribute no 1 of the class (need not to be called)
        self.salary = 50000                 # data attribute no 2 of the class (need not to be called)
        self.designation = "abc"            # data attribute no 4 of the class (need not to be called)

    def travel(self, destination):          # method 1 of the class (needs to be called later)  
        print(f"Sam is traqvelling to {destination}")    

# creation of an object/instance of the class
sam = employee()

# printing the attributes
print(sam.id)
print(sam.salary)
print(sam.designation)

# calling the method 1 of the class
sam.travel("JAMMU")