#Loop is when a group of instructions is repeated
#Types of loops: 1.Count control 2. Condition control

#1. Count control --> A count control loop is implemented using a for loop. It is when it is repeated a fixed number of times. 

print("loop with only end value")
#For loop variations:
for i in range(5):  #i is a variable (not fixed). Range is a function. End count is exclusive
    print(i) # i value starts at 0 because there is no default starting value provided.

print("\nloop with start and end value")
# for loop with starting and ending
for n in range(36, 59): #range is a function. 36-> starting number 100->ending number. End count is exclusive
    print(n)

print("\nloop with start, end, and step values")
#for loop with starting, ending and steps
for a in range(10, 73, 5): #range function: 10->starting number 100->ending number 5->step number (default step number is 1)
    print(a)

print("\nloop in a list")
#for loop in a list
animals = ['dog', 'cat', 'turtle', 'ferret']
for item in animals:
    print(item)


#2. Condition control --> Implemented using a while loop. Not a fixed number of times, run while condition is 'true'
table_number = int(input("What number would you like to use for the table?"))
limit =int(input("What number would you like to be the limit?"))
starter = 1

while starter <= limit:
    print(starter * table_number)
    starter = starter + 1