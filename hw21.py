class dog:
    species="mammal"
    def __init__(self, name, age):
        self.name=name
        self.age=age
a=dog("a",3)
b=dog("b",5)
print("a is a {}".format(a.species))
print("b is also a {}".format(b.species))
print("{} is {} years old".format(a.name , a.age))
print("{} is {} years old".format(b.name,b.age))