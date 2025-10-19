#x = None # 1. Initialize x to a default va
while True:
    try:
        x = int(input("Enter the value of x ")) 
    except ValueError:
        print("x is not an integer ") 
    else:
        # The 'else' runs ONLY if the 'try' block succeeds (i.e., NO exception was raised)
        break

print(f"x is {x}")