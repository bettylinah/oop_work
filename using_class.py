class Student:
    ...



def main():
    student = get_student()
    print(f"{student.name} from {student.house}")


def get_student():
    student = Student()
    student.name = input("Enter your name: ")
    student.house = input("Enter your house: ")
    return student


if __name__ == "__main__":
    main()


# class AKA a method
class Student:
    def __init__(self, name, house):
        self.name = name
        self.house = house



def main():
    student = get_student()
    print(f"{student.name} from {student.house}")


def get_student():
    student = Student()
    student.name = input("Enter your name: ")
    student.house = input("Enter your house: ")
    return student


if __name__ == "__main__":
    main()

#using RAISE

class Student:
    def __init__(self, name, house):
        if not name:       #raise is used to raise exceptions in class
            raise ValueError("Name cannot be empty")
        if house not in ["kabaka","wateso""ravenclaw"]:
            raise ValueError("invalid house name")
        self.name = name
        self.house = house



def main():
    student = get_student()
    print(f"{student.name} from {student.house}")


def get_student():
    student = Student()
    student.name = input("Enter your name: ")
    student.house = input("Enter your house: ")
    return student


if __name__ == "__main__":
    main()

#PROPERTIES AND DECORATERS
#propertiesc
class Student:
    def __init__(self, name, house):
        if not name:       #raise is used to raise exceptions in class
            raise ValueError("Name cannot be empty")

        self.name = name
        self.house = house

    def __str__(self):
        return f"{self.name} from {self.house}"

    @property           # getter        #
    def house(self):
        return self._house

    @house.setter             # setter
    def house(self,house):
        if house not in ["kabaka","wateso","ravenclaw"]:
            raise ValueError("invalid house name")
        self._house = house

def main():
    student = get_student()
    print(f"{student.name} from {student.house}")

def get_student():
    student = Student()
    student.name = input("Enter your name: ")
    student.house = input("Enter your house: ")
    return student


if __name__ == "__main__":
    main()


