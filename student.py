def main():
    name=get_name()
    house =get_house()
    print(f"{name} from {house}")

def get_name():
    name=input("Enter your name: ")
    return name
def get_house():
    house=input("Enter your house: ")
    return house
if __name__=="__main__":
    main()
#or you can also do this both are correct

def main():
    name,house=get_student()
    print(f"{name} from {house}")

def get_student():
    name=input("Enter your name: ")
    house = input("Enter your house: ")
    return name, house # this is a tuple because of the comma python knows its a tuple its not a must you put () bt you can put them .bt if you want to change something you have to surround house and name with [] to indicate its a list cause tuples are not mutable
if __name__=="__main__":
    main()
#TUPLE ARE IMMUTABLE
#we are going to solve the one below using a tuple
def main():
    student=get_student()
    print(f"{student[0]} from {student[1]}")

def get_student():
    name=input("Enter your name: ")
    house = input("Enter your house: ")
    return name, house
if __name__=="__main__":
    main()
#all this above work there just different approach

def main():         #this is an example of what i was saying about tuple and list cause know we are able to modify it.
    student=get_student()
    if student[0]=="padma":
        student[1]="jaba"
    print(f"{student[0]} from {student[1]}")

def get_student():
    name=input("Enter your name: ")
    house = input("Enter your house: ")
    return [name, house]
if __name__=="__main__":
    main()
#using dictionary

def main():
    student=get_student()
    if student["name"]=="padma":
        student["house"]="jaba"
    print(f"{student['name']} from {student['house']}")

def get_student():
    student={}
    student["name"]=input("Enter your name: ")
    student["house"]=input("Enter your house: ")

    return student
if __name__=="__main__":
    main()