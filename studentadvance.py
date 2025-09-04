class Student:
    def __init__(self, name, house):
        self.name = name
        self.house = house

    def __str__(self):
        return f"{self.name} from {self.house}"


    @classmethod
    def get(cls):
        name=input("Enter your name: ")
        house=input("Enter your house: ")
        return cls(name, house)



def main():
    student = Student.get()
    print(student)





if __name__ == "__main__":
    main()


# know diff btwn class method and decoratars and inheritance