# USE OF INHERITANCE
class Wizard:
    def __init__(self,name):
        if  not name:
             raise ValueError ("Name cannot be empty")
        self.name=name

        ...





class Student(Wizard):
    def __init__(self, name, age):
        super().__init__(name)
        self.name = name
        self.age = age

    ...

class Teacher(Wizard):
    def __init__(self, name, subject):
        super().__init__(name)
        self.name = name
        self.subject = subject

    ...
wizard=Wizard("alibi")
student=Student("John", "gryfindorr")
teacher=Teacher("linah","compscience")


