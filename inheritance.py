# # Parent class - general animal
# class Animal:
#     def __init__(self, name):
#         self.name = name
    
#     def eat(self):
#         return f"{self.name} is eating"
    
#     def sleep(self):
#         return f"{self.name} is sleeping"

# # Child class - specific animal
# class Dog(Animal):
#     def bark(self):
#         return f"{self.name} says woof!"

# # Create a dog - using positional argument
# my_dog = Dog("Buddy")
# # Or with named argument
# my_dog2 = Dog(name="Max")

# # Dog can do animal things (inherited)
# print(my_dog.eat())    # Buddy is eating
# print(my_dog.sleep())  # Buddy is sleeping

# # Dog can also do dog things
# print(my_dog.bark())   # Buddy says woof!































class Animal:
    def __init__(self, name):
        self.name = name
        self.is_pet = True

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # Pass name to parent's __init__
        self.breed = breed      # Dog-specific attribute
    
    def describe(self):
        return f"{self.name} is a {self.breed}"

# Create dogs with breeds - positional arguments
golden = Dog("Buddy", "Golden Retriever")

# Or with named arguments (clearer)
poodle = Dog(name="Max", breed="Poodle")

print(golden.describe())  # Buddy is a Golden Retriever
print(golden.is_pet)      # True (inherited from Animal)