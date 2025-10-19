class Students:
    def __init__(self, name, house):
        self.name=name
        self.house= house
    
    ...





def main():
    student =get_student()
    
    print(f"{student.name} from {student.house}")



def get_student():
    student=Students()
    student.name= input("name: ")
    student.house=input("House:")




if __name__ =="__main__":
    main()