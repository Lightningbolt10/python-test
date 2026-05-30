try:
    def add(a,b):
        return(a+b)
    
    def subtract(c,d):
        return(c-d)
    
    def divide(e,f):
        return(e/f)
    
    def multiply(g,h):
        return(g*h)
    
    choice = input("Do you want to add,subtract,multiply,divide")

    num1= float(input("enter your first number"))
    num2= float(input("enter your number"))

    if choice == "add":
        print(num1, "+", num2,"=",add(num1,num2))
    elif choice == "subtract":
        print(num1, "-", num2,"=",subtract(num1,num2))
    elif choice == "divide":
        print(num1, "/", num2,"=",divide(num1,num2))
    elif choice == "multiply":
        print(num1, "*", num2,"=",multiply(num1,num2))

except ZeroDivisionError:
    print("the number cannot be divided by zero")

except ValueError:
  print("a number not a letter")

