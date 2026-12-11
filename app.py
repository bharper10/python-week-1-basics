print("this thing finally works") # prints outputs
print("Brooklyn Harper") # prints outputs

# Variable = A container for a value (string, integer, float, float, boolean) A variable behaves as if it was the value it contains
name = input(" what is your first name?") # this asks for a string input/ a word/string of characters input
print("my first name is " + name ) # the plus sign means I am adding a variable into the sentence

last_name = input("what is your last name?")
my_last_name = "your last name" # a string variable is identified by quotation marks
# a string variable is surrounded by double quotation " " or single quotations ' ' whichever you use, you must be consistent
print("my first name is" + name + "my last name is" + last_name)
# number variables--integers, floats
# integer is a whole number
# float is a decimal
prompt = int(input("what is your age?"))
age = 24
# print("my age is " + str(age))
print(f'my age is {age}') # f string
# type conversion is when we convert one type to another
# boolean types
# true or flase
sunny0utside = True #/or False
classinsession = True # / or False
prompt1 = input("is class in session?")
prompt2 = input("Is it sunny outside?")
print(f'class is in session {classinsession}')
print(f'sunny outside?{sunny0utside}')
# float input
prompt3 = input("what is the price of Bulls Tickets?")
bullsTickets= 300.00
print(f'the price of Bulls Tickets?{bullsTickets}')
