# P1. Write a function that takes a temperature in Celsius and returns it in Fahrenheit.

# def celsius_to_fahrenheit(c):
#     return (c * 9/5) + 32
# print(celsius_to_fahrenheit(100))
# print(celsius_to_fahrenheit(0))

# P2 .Write a function that prints "Hi" instead of returning it, then explain what print(function()) shows.

# def say_hi():
#     print("Hi")
# print(say_hi())

# P3.Predict the output: a variable x = 5 outside a function, and the function sets a local x = 100 and prints it, then print x again outside.

# x = 5
# def show():
#     x = 100
#     print("Inside:", x)
# show()
# print("Outside:", x)

#P4. Write a function that increments a global counter variable by 1 every time it is called.

# x = 10
# def add():
#     global x
#     x = x + 1
#     return x

# print(add())
# print(add())

# P5. Write greet(name, greeting="Hello") and call it both with and without the second argument

# def greet(name,greeting = "Hello sir"):
#     return f"{greeting}  {name}"

# print(greet("Utkarsh"))
# print(greet("Utkarsh","Good morning"))


# P5. Write a function that builds a full address from city, state and pin, and call it using keyword arguments in a different order.

# def address_city(city : str,state : str,pin : int):
#     return f"{city} is your city {state} is state and {pin} is pin "
# print(address_city("Azamgarh", "Uttar Pradesh", 223221))

# P6. Write a function that takes a list and returns the sum of all even numbers in it.
# def my_list(l):
#     total = 0
#     for n in l:
#         if n % 2 == 0:
#             total += n
#     return total
# print(my_list([1,2,3,4,5,6,7,8,9,10]))

