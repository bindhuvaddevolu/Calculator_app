# importing modules
import addition
import subtraction
import multiplication
import divison
import modulus_divison

operations = (
    "1. Addition\n",
    "2.Subtraction\n",
    "3.Multiplication\n",
    "4.Divison\n",
    "5.Modulus_divison\n"
)


# main function
if __name__ == "__main__":
    print(*operations)
    choice = int(input("Please select your operation: "))
    if choice == 1:
        a,b = map(int,input("Please enter two values with space: ").split())
        res = addition.add(a,b)
        print("Sum of two numbers is: ",res)
    elif choice == 2:
        a,b = map(int,input("Please enter two values with space: ").split())
        res = subtraction.sub(a,b)
        print("Subtraction of two numbers is: ",res)
    elif choice == 3:
        a,b = map(int,input("Please enter two values with space: ").split())
        res = multiplication.mul(a,b)
        print("Multiplication of two numbers is: ",res)
    elif choice == 4:
        a,b = map(int,input("Please enter two values with space: ").split())
        res = divison.div(a,b)
        print("divison of two numbers is: ",res)
    elif choice == 5:
        a,b = map(int,input("Please enter two values with space: ").split())
        res = modulus_divison.mod(a,b)
        print("modulus_divison of two numbers is: ",res)
    else:
        print("Please select in between 1 - 5")
    
    

