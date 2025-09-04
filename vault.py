class Vault:
    def __init__(self,dollars=0 , pounds=0, shillings =0):
        self.dollars = dollars
        self.pounds = pounds
        self.shillings = shillings

    def __str__(self):
        return f"{self.dollars} Dollars, {self.pounds} Pounds, {self.shillings} Shillings "

    def __add__(self, other): # called operater overloading it used to overload the real use of an operator ex + is being overloded
        dollars = self.dollars + other.dollars
        pounds = self.pounds + other.pounds
        shillings = self.shillings + other.shillings
        return Vault(dollars, pounds, shillings)

potter = Vault(100,50,25)
print(potter)



weasly = Vault(35,64,44)
print(weasly)

# pounds=potter.pounds + weasly.pounds
# shillings=potter.shillings + weasly.shillings
# dollars=potter.dollars + weasly.dollars
#
# total= Vault(dollars,pounds,shillings)
# print(f"Total is {total}")

# or you ca
# n use this apart from what i have commented out
total = potter + weasly
print(total)
