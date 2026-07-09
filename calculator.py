def get_number(prompt):
    while True:
        try :
            return float(input(prompt))
        except ValueError:
            print('Error: Please enter a valid number.')

while True:
    operation = input('Hi! Please choose an operation (addition/subtraction/multiplication/division/exit): ')
    
    if operation == 'exit':
        print('Exiting the calculator. Goodbye!')
        break

    if operation in ['addition', 'subtraction', 'multiplication', 'division']:
        num1 = get_number('Enter the first number: ')
        num2 = get_number('Enter the second number: ')
    
        if operation == "addition":
            result = num1 + num2
            print(f'The result of {num1} + {num2} is: {result}')
        
        elif operation == "subtraction":
            result = num1 - num2
            print(f'The result of {num1} - {num2} is: {result}')
    
        elif operation == 'multiplication':
            result = num1 * num2
            print(f'The result of {num1} * {num2} is: {result}')
    
        elif operation == 'division':
            if num2 == 0:
                print('Error: Division by zero is not allowed.')
                continue
            result = num1 / num2
            print(f'The result of {num1} / {num2} is: {result}')
    
    else:
        print('Invalid operation. Please choose a valid operation: addition, subtraction, multiplication, division.')
        