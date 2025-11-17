print("Hello Aalto!")
print("I am learning AI", "and", "I love Phython")
print('Python for "beginners"')
course = 'Python for beginners'
print(course [0])
print(course [-1]) #the first index is P and the last -1 will give s
print(course [0:3])
print(course [0:]) #this will show all index
another = course [:]
print(another)
name = 'Jennifer'
print(name[1:-1])
course = '''
Hi John,
We are happy to have you in our team.
Welcome
PS.'''
print(course)
#formatted strings
fist = 'John'
last = 'Smith'
message = fist + ' (' + last +') a coder'
print(message)
course = 'Python for beginners'
print(len(course)) #input for the limit of the caracters 
#and showing the numbers of the caracters in the text

#methods
print(course.upper())
print(course.lower())
print(course.find('y')) #found the first index
print(course.find('O')) #there is no capital O and that's why the result will be -1
print(course.find('beginners')) #it starts at index 11
print(course.replace('beginners', 'absolute beginners'))
print(course.replace('P', 'J'))
print('Python' in course) #boolean in indicates on boolean value
print('python' in course) #boolean False because Python with a capital letter


#Arithmetic operations

# test update

