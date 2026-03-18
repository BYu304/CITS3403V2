def square(x):
    return x**2

def main():
    print("This is the main function.")
    x = int(input("What is the value of x?"))
    square(x)
    print(f"That number squared is :{square(x)}")
    
main()