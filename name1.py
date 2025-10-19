name=input("Enter your name")

with file=open("name.txt", "a")
file.write(f"{name}\n")
file.close()