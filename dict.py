'''students={"Hermione":"Gryffindor",
"harry":"Gryffindor",
"Ron":"Gryffindor",
"Draco":"Slytherin",
} #dictotarny to associate things


print(students["Hermione"])
print(students["Draco"])

for student in students:
    print(student, students[student])'''

students=[
    {"name":"Hermione","house":"Gryffindor","patrous":"0tter"},
    {"name":"Ron","house":"Gryffindor","patrous":"Jack Russel"},
    {"name":"darco","house":"Slytherin","patrous":"None"}


]


for student in students:
    print(student["name"], student["house"] ,sep=",")