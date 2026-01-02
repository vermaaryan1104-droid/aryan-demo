class Dog:
    def __init__(self, name, age):
        print(f"Creating a new dog named {name}")
        self.name = name  # self.name means "my name is..."
        self.age = age

    def bark(self):
        print(f"{self.name} says: Woof!")

    def describe(self):
        print(f"I am {self.name} and I am {self.age} years old")


# Create two dogs - __init__ runs automatically each time
dog1 = Dog("Buddy", 3)   # Output: Creating a new dog named Buddy
dog2 = Dog("Max", 5)     # Output: Creating a new dog named Max

# Each dog knows its own name through self
dog1.bark()      # Buddy says: Woof!
dog2.bark()      # Max says: Woof!

dog1.describe()  # I am Buddy and I am 3 years old
dog2.describe()