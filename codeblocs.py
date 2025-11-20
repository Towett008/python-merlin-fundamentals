# password = "" # Empty string
# while password != "letmmein":
#   password=input("Give me your password: ")
# print("Acess Granted!")


# #Python methods for loopind actions
# # enumerate() : usefull when we want both index and value
# names = ["Bill", "John", "James"]
# for index,name in enumerate(names):
#   print (index, name)

# for x in range(3):
#   print(x)
#   for y in range(2):
#     print(f"({x} : {y})")

# # Comprehesion : list comprehesion python fancy synatax for doing loops - loop one liners
# squares = []
# for x in range (5):
#   squares.append(x)

# print(squares)

# squares = [i * i for i in range(5)]
# print (f"Squares list comprehension {squares}")
# #traditional loop
# t_squares = []
# for i in range (5):
#   multiples = i * i
#   t_squares.append(multiples)
# print("traditional loop returning a list{t_squares}")

# def greet_function():
#   greeting = "Hello, from python codeblocks"
#   return greeting
# # parameters are placeholders for input in a function - max 6 - functions are reusable
# def add(a,b):
#   result = greet_function()
#   sum = a + b
#   return f"{result} : {sum}"

# print(greet_function())
# print(add(20,10)) #20,10 function arguments -> fulfilment for the parameters

# def calculate_area(radius):
#   """ calculate the area of a circle ggiven the radius"""
#   import math
#   return math.pi  * radius ** 2
# print(calculate_area(10))
def summarize_data(numbers):
    """Reference comments above"""
    if not numbers:
        return {"error": "No data provided"}

    total = 0
    count = 0
    smallest = float('inf')
    largest = float('-inf')

    for num in numbers:
        total += num
        count += 1

        if num < smallest:
            smallest = num

        if num > largest:
            largest = num

    average = total / count

    op_dict = {"count": count,"sum": total, "min": smallest,"max": largest,"average": round(average, 2) }
    return op_dict


if __name__ == "__main__":
    user_input = input("Enter numbers separated by commas: ")

    try:
        numbers = [float(x.strip()) for x in user_input.split(",") if x.strip()]
        result = summarize_data(numbers)
        print(result)
    except ValueError:
        print("Please enter only numeric values.")

