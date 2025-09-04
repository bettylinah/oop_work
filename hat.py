import random
class Hat:
    def __init__(self):
        self.houses =["syletherin","ravenclaw","glyfindorr","hufflepuff"]

    def sort(self,name):
        house=random.choice(self.houses)
        print(name, "in", house)



hat = Hat()
hat.sort("Harry")

#another ex without using   self AND A DECORATAR CALLED @CLASSMETHOD

class Hat:

    houses =["syletherin","ravenclaw","glyfindorr","hufflepuff"]

    @classmethod
    def sort(cls,name):
        house=random.choice(cls.houses)
        print(name, "in", house)


Hat.sort("Harry")





