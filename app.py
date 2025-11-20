# Variables -  named storage refrence for information
# Variables will recieve data types from the value they store
# data type - format of data : Cynthia - text, 0 -  number, 0.23 - decimal
# nameofvariable = value
# When naming a variable observe the following
#Variable name should have meaning in reference to the value being stored
# Variable name should not contain empty spaces -  use an underscore to represent a space
# Variables are case sensitive

name =  "Cynthia" #String : value encloses in qoutes - string
number_one = 27 #Interger: wholesome numbers - without decimal notations
number_two = 22.00 #float : decimal notation
boolean_variable = True # boolean : represernts True or False
list_variable = ["Cynthia", 12, 7.35, True]# list collection :grouping of elements
set_variable = {2,3,4,5}#Set colection : collection of unique elements
tuple_variable = ("Cynthia", 12)#Tuple collection
dictionary_variable = {
    "name" : "Joseph Mbugua",
    "class" : "Merlin Class",
    "Student_id" : 789999
} #Dictionary is a collection of related information
none_variable = None # none is the refrence for the datatype and not empty
# how to output - print(Specify_what_to_print) method : Outpu will be reflected in the terminal
print (name)
print (set_variable)

# for input taking in python via the terminal - input()
user_name =  input("Enter username ")
user_email = input("Enter useremail ")
#Formated string print: We can attach statements dynamically with variables
print(f"The username is {user_name} and the useremail is {user_email}")
user_name = "Not taking username's at the moment"
print(user_name)

# Control flow
#if, elseif run if the condition is true, if not then becames false and runs the else
# else it runs nothing if the else block is not provided
# if condition:
#     execution
# elif condition:
#     execution
# else:
#     execution
# code blocks - a group of code that executes a particular output
age = int(input("Enter age"))
if age > 18:
    print("This person is  a young adult")
elif age == 18:
    print("This persons age is at 18")
elif age < 18:
    print("This persons age is less than 18")
else:
    print("The age comparison does not meet ondition set")
#TYPE CASTING - Changin a variable from one data type to another
#Wrap the value inside the data tye method
# Event entry program - if the user is above 18 -> gain admission and receive a complimentary drink
# - if user is btw range 16-18 -> gain admision and receive a juice
# - if useris beloe e6 - > gain admision

age = int(input("Enter you age"))
attendee_name =  input("Enter you name")
if age > 18:
    print(f"{attendee_name} can enter and receive a drink!")
elif age >=16 and age<=18:
    print("can enter but receive a juice pack!")
elif age < 16:
    print(f"{attendee_name} is too young cannot enter !!")



    a = 10
    b = a + a

    f_name = "Cynthia"
    l_name = "Mbugua"
    print(f_name +" "+l_name)

    c = 7
    d = 3
    e = c * d
    print(e)
    d *= 10 # d * 10 =30
    print(d)
        
x = 10
y=6


x = [ "jeep", "suv"]
y = [ "jeep", "suv"]

z = x
print (x is z)# true
print (x is y)# false . Whatever is in x and y are independent.They are not equated

print("sedan" in x) # Checkig for membership in a particular object

# string 
# use for text manipulation
example_string = "Python"
#common operatons
len(example_string)
print(example_string.upper())
print(example_string.lower()) #lower case
# substring : slice a string and return a portion selected
print(example_string[3:6]) # index position of each letter starts frm 0

list_letters = ["a","b", "c"]
#join
joined_statments = " ".join(list_letters)
print(joined_statments) # a b c

#isinstance
x =  100
print(isinstance(x,int)) #true, false

#Collection / sequences - grouping of data - mutable, immutable
#list
#odering in list is refrencing as index positioning -  start from 0
#Size :number of items inside the list - len()3
#index positioning in a collection size - 1
#Acess of items in the list is via index positioning
# Changable: ability to add(update), remove , updtate
# list items can be of any data type
list_fruits = ["apple", "Banana", "apple", "Orange"]
print(list_fruits)
print(len(list_fruits)) # Lenght
#Acess items viua index positioning
print(list_fruits[0]) # apple
print(list_fruits[-1]) # access list items in a list
print(list_fruits[2:4])# range indexing . Prints value 3 -4
#Remove items from tje list
list_fruits.pop(0)
#append allows adding elements in the list
list_fruits.append("pear")
#update
list_fruits[0] = "cherry"
#set
#Dictionary
# tupple - immutable sequence cannot be changed,items of the same data type
coordinates = (5,10,15,15)
one_item_tuple = (2,)
#Opeartions on tupple
print(len(coordinates))
# Ordered : index positioning,allow duplicates but items of the same value
print(coordinates[0]) #5
print(coordinates[-1]) #15
print(coordinates[0:3])

# update values in a tupple(type casting) (remove,update) tuple -> list -> tuple
changed_coordinates =  list(coordinates)
print(changed_coordinates)
changed_coordinates.pop(1) # remove ("element")
changed_coordinates[1]= 0.05
coordinates = tuple(changed_coordinates)
print(coordinates)
#delete a tuple completly
del one_item_tuple


# sets - unordered , unchangable, unindexed,only print unique items , removes duplicates
#Sets sees false as 0
set_fruits = {'banana', 'apple','pear', False , 0}
print(len(set_fruits))
# to acess items in a set refrence for .... in loop
# loop : allows you to repeat task
for fruit in set_fruits:
    print(fruit) #print out every single element as ana entity

#Set cnnot changed but will allow addition : add()
set_fruits.add("orange")
print(set_fruits)

# set aloows addition of any vollection: update()
set.update(list_fruits)
print(set_fruits)
# remove items
set_fruits.remove(7)
set_fruits.update(list_fruits)
set_fruits.discard("banana") 

# dictinary : storage of data values in key and value pairs
# oredered, changable, wont allow duplicates

my_vehicle = {
    "brand" : "toyota",
    "model" : "corolla",
    "year" : 2007,
    "engine" : "EFT56",
    "Ntsareg" : False
    }
print(my_vehicle)
# access items from a dictionary using the key
print(my_vehicle["brand"])
print(my_vehicle.get("brand"))
print(len(my_vehicle))
print(my_vehicle.keys())#list all the dictinary keys
print(my_vehicle.values())#list 
print(my_vehicle.items() )
print("brand" in my_vehicle) # true : check if a key exixst in a dictionary
# Changing value thta a key points to
my_vehicle["model"] = "x78"
my_vehicle["year"] = 2008

#Update a dictionary - ading a new key and value pair
my_vehicle["reg_name"] = " Joseph Mbugua"
my_vehicle.update({"chasis_no": 38456789})
print(my_vehicle)
# remove items from a list
print(my_vehicle.pop("reg_name"))
print(my_vehicle)
del my_vehicle["Ntsareg"]
print(my_vehicle)



# Nested collection 
x = [["apple", "pear"], "Cynthia", "Miriam", (1,99,89), False, {"fullname": "j mbugua", "staff_id" :54677 }  ]


# access the staff_id and print it
print(x[5]["staff_id"]) #54677

myfamily = {
    "father": {
        "name" : "John",
         "year" : 1988

    },
    "mother": {
        "name" : "Jane",
        "year" : 1988
    }
}
mother_name = myfamily["mother"]["name"]
print(mother_name)





    
    
