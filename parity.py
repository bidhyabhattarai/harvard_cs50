'''x=int(input(" enter the value of x"))

if x%2==0: 
    print("it's even ")
else:
    print("odd")'''

def main():
    x=int(input("enter x"))
    if is_even(x):
        print("Even")
    else :
        print("odd")

def is_even(n):
    if n% 2 ==0:
        return True
    else:
        return False
    

main()