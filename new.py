name=input("what's your name? ").strip().title()
#remve Whitespace from str
#name = name.strip().title()

'''#capatilaze user's name
#name=name.capitalize() #just the first letter 
name=name.title()#whole captial of all first letter '''

#split users name into first and last name 
first, last =name.split(" ")
# Say hello to user 
print(f"hello, {first}",)



#print("hello,\"friend\"")
