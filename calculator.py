'''x=float(input("Enter the value of x "))

y=float(input("Enter the value of y "))

#z=int(x)+int(y)

#print(int(x)+int(y))

z=round(x/y,2)
print(f"{z:,}")'''

def main():
    x=int(input("what's x ? "))
    y=int(input("what's y ? "))
    print("x aqu is ", square(x))


def square(n):
   return  n*n


if __name__=="__main__":
    main()

