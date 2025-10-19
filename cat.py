'''i=0
while i<3:
    print("Meow")
    i+=1'''


'''for i in [0,1,2]:
    print("meow")'''

'''for i in range(3):
    print("Meow")'''
    

#print("meow\n"*3, end="" )


#matching the user expectation in loop 
'''while True: 
    n= int(input("What's n ?"))
    if n<0:
        continue
    else:
        break

for i in range(n):
    print("Meow")'''


def main():
    number = get_number()
    meow(number)

def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            return n   # return only when condition is satisfied

def meow(n):
    for _ in range(n):
        print("meow")

main()
