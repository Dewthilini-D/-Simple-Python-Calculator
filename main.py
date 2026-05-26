firstNumber=int(input("Enter the first number: "))
function=str(input("Enter the function (+, -, *, /): "))
secondNumber=int(input("Enter the second number: "))

if function == "+":
    output = firstNumber + secondNumber
elif function == "-":
    output = firstNumber - secondNumber
elif function == "*":
    output = firstNumber * secondNumber
elif function == "/":
    output = firstNumber / secondNumber

print("The answer is: ", output)