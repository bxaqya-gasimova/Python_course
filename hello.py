import math
print("Hello Aalto!")
print("I am learning AI", "and", "I love Phython")
print('Python for "beginners"')
course = 'Python for beginners'
print(course[0])
print(course[-1])  # the first index is P and the last -1 will give s
print(course[0:3])
print(course[0:])  # this will show all index
another = course[:]
print(another)
name = 'Jennifer'
print(name[1:-1])
course = '''
Hi John,
We are happy to have you in our team.
Welcome
PS.'''
print(course)
# formatted strings
fist = 'John'
last = 'Smith'
message = fist + ' (' + last + ') a coder'
print(message)
course = 'Python for beginners'
print(len(course))  # input for the limit of the caracters
# and showing the numbers of the caracters in the text

# methods
print(course.upper())
print(course.lower())
print(course.find('y'))  # found the first index
# there is no capital O and that's why the result will be -1
print(course.find('O'))
print(course.find('beginners'))  # it starts at index 11
print(course.replace('beginners', 'absolute beginners'))
print(course.replace('P', 'J'))
print('Python' in course)  # boolean in indicates on boolean value
print('python' in course)  # boolean False because Python with a capital letter


# Arithmetic operations

print(5*6)
print(10/3)  # floating number
print(10//3)  # we get integer
print(10 ** 3)  # in power
x = 10
x = x + 3
# or x += 3
print(x)
x = 10
x -= 3
print(x)

# Operator precedence
x = 10 + 3 * 2
print(x)
x = 10 + 2 * 2 ** 2
print(x)
x = (2 + 3) * 10 - 3
print(x)

# Math functions
x = 2.9
print(round(x))
print(abs(-2.9))
# math modules
print(math.ceil(2.9))
print(math.floor(2.9))

# if statements
# if it's hot - It is a hot day, Drink plenty of water,
# otherwise if it id cold- It is a cold day, Wear warm clothes,
# otherwise It is a lovely day


is_hot = False
is_cold = True
if is_hot:
    print("It is a hot day")
    print("Drink plenty of water")
elif is_cold:
    print("It is a cold day")
    print("Wear warm clothes")
else:
    print("It is a lovely day")

is_hot = False
is_cold = False
if is_hot:
    print("It is a hot day")
    print("Drink plenty of water")
elif is_cold:
    print("It is a cold day")
    print("Wear warm clothes")
else:
    print("It is a lovely day")

price = 1000000
has_good_credit = True
if has_good_credit:
    down_payment = 0.1 * price
else:
    down_payment = 0.2 * price
    
print(f"down payment: ${down_payment}")

