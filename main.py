try:
    age = int(input("Enter the age: "))

except ValueError:
    print("Make sure to type in an integer")
    

else:
    if age % 2 == 0:
        print("Your age is even")
    else:
        print("Your age is odd")



