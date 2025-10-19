import re 


email=input("What's your email? ").strip()#space 

if re.search(r"^[^@]+@[^@]+\.edu$",email): #r for using blackslash ^@ memans all character except @ |for or
    print("Valid")
else:
    print("Invalid")

