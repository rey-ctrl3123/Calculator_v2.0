print('Welcome to The Calculator!')
print('Enter Your Choice')
print('(1) Addition')
print('(2) Subtraction')
print('(3) Multiplication')
print('(4) Division')
print('(5) Exit')

choice = int(input('Enter your choice:- '))
x = int(input('Enter your First Number:- '))
y = int(input('Enter your Second Number:- '))

def addition(x,y):
    print(f"First Number:- {x}")
    print(f"Second Number:- {y}")
    return x+y
def subtraction(x,y):
    print(f"First Number:- {x}")
    print(f"Second Number:- {y}")
    return x-y
def multiplication(x,y):
    print(f"First Number:- {x}")
    print(f"Second Number:- {y}")
    return x*y
def division(x,y):
    print(f"First Number:- {x}")
    print(f"Second Number:- {y}")
    if y == 0:
        print("Invalid Operation")

    return x/y
def exit():
    print('Thank you for using the Calculator')

while choice != 5:

    if choice == 1:
        print('The Addition Is:- ', addition(x,y))
        choice = int(input('Enter your choice:- '))
        x = int(input('Enter your First Number:- '))
        y = int(input('Enter your Second Number:- '))


    elif choice == 2:
        print('The Subtraction Is:- ', subtraction(x,y))
        choice = int(input('Enter your choice:- '))
        x = int(input('Enter your First Number:- '))
        y = int(input('Enter your Second Number:- '))


    elif choice == 3:
        print('The Multiplication Is:- ', multiplication(x,y))
        choice = int(input('Enter your choice:- '))
        x = int(input('Enter your First Number:- '))
        y = int(input('Enter your Second Number:- '))

    elif choice == 4:
        print('The Division Is:- ', division(x,y))
        choice = int(input('Enter your choice:- '))
        x = int(input('Enter your First Number:- '))
        y = int(input('Enter your Second Number:- '))

    else:
        exit()

