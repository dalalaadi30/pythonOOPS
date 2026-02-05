# importing a class from other python file 

from chatbook_project import chatbook
user1 = chatbook()
#print(user1._chatbook__name)    # ENCAPSULATION syntax to see the encapsulated attribute.
print(user1.id)

user2 = chatbook()
print(user2.id)

user3 = chatbook()
print(user3.id)

user4 = chatbook()
print(user4.id)
# GETTER & SETTER

#print(user1.get_name())          # using the get_name method from the chatbook project to access encapsulated attributes.         
#user1.set_name("AGENT X")        # using the set_name method from the chatbook project to make changes in the encapuslated attributes. 
#print(user1.get_name())          # re-using the get_name method to check if the changes have been made or not.


# Functions vs Methods: 

#lst = [1,2,3,4]    # this is a function
#a = len(lst)
#print(a)

#user1 = chatbook()
#user1.message()      # This is a method. Basically a function of a class 


