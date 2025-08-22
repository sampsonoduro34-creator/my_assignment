# Task 1
def task1():
    integer_var = 10
    float_var = 5.75
    string_var = "Hello"
    boolean_var = True

    print(integer_var, type(integer_var))
    print(float_var, type(float_var))
    print(string_var, type(string_var))
    print(boolean_var, type(boolean_var))


# Task 2
def task2():
    num_float = 19.99
    num_int = int(num_float)
    print(num_int, type(num_int))

    num_integer = 50
    num_str = str(num_integer)
    print(num_str, type(num_str))

    str_num = "50"
    num_float2 = float(str_num)
    print(num_float2, type(num_float2))


# Task 3
def task3():
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    print(f"Hello, {first_name} {last_name}!")


# Task 4
def task4():
    age = 20
    print("You are " + str(age) + " years old.")
    print("Explanation: Cannot add a string and integer directly. Convert int to string first.")


# Task 5
def task5():
    fav_word = input("Enter your favourite word: ")
    repeat_count = int(input("How many times should I repeat it? "))
    print((fav_word + " ") * repeat_count)

