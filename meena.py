my_integer=5
my_float=2.3
my_string="good morning"
my_boolean=False

print(my_integer, type(my_integer))
print(my_float,type(my_float))
print(my_string,type(my_string))
print(my_boolean,type(my_boolean))


#float to integer#
price=19.99
new_price=int(price)
print(new_price,type(new_price))

#integer to string#
number=50
text_number=str(number)
print(text_number,type(text_number))

#string to float#
string_number="50"
float_number=float(string_number)
print(float_number,type(float_number))

#ask user name#
first_name=input("Enter your first name:")
last_name=input("Enter your last name:")

#greeting#
print("Hello,", first_name,last_name + "!")

#ask for the word#
word=input("Enter your favourite word:")

#ask how many times to repeat it#
times=input("How many times should i repeat it?")

#print the word that many times,separated by spaces#
print((word + " ")*times)


