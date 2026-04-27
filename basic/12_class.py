"""
Object-Oriented Programming (OOP) is a paradigm that organizes software design around **data**, or objects, rather than functions and logic.

- Provides a clear structure to programs
- Makes code easier to maintain, reuse, and debug
- Helps keep your code DRY (Don't Repeat Yourself)
- Allows you to build reusable applications with less code
- **Class:** A blueprint or template for creating objects.
- **Object:** An "instance" of a class. If a class is a blueprint for a house, an object is the actual house built from it.

"""

# -----------------------
# Defining a simple class
class MyClass:
  x = 5

# Creating an object (Instance)
p1 = MyClass()
print(p1.x)

# -----------------------
# Defining an empty class
class Person:
    pass

p1 = Person()
# Add properties
p1.name = "John"
p1.age = 36
print(p1.name)
print(p1.age)

# -----------------------
# Use of __init__()
# * **The Constructor:** It is used to assign values to object properties or 
# other operations that are necessary to do when the object is being created.
class Person:
  def __init__(self, name, age=10):
    self.name = name
    self.age = age
  def my_func():
    # self.name   # Error
    print("nothing")

p1 = Person("John", 36)

print(p1.name)
print(p1.age)

# -----------------------
"""
The `self` parameter is a reference to the **current instance** of the class.

* **Purpose:** It is used to access variables that belong to the class.
* **Naming:** It does not have to be named `self`; 
              you can call it whatever you like, 
              but it **must** be the first parameter of any function in the class.
"""
class Car:
  def __init__(mysillyobject, brand, model):
    mysillyobject.brand = brand
    mysillyobject.model = model

  def drive(abc):
    print("The " + abc.model + " is driving!")

c1 = Car("Toyota", "Corolla")
c1.drive()

# -----------------------
"""
Properties (attributes) can be defined at the class level or the instance level.

* **Instance Properties:** Defined inside `__init__`. Unique to each object.
* **Class Properties:** Defined directly in the class. Shared by all instances of that class.
"""
class Dog:
    species = "Canis familiaris" # Class Property

    def __init__(self, name, age):
        self.name = name         # Instance Property
        self.age = age           # Instance Property

buddy = Dog("Buddy", 9)
miles = Dog("Miles", 4)

print(buddy.species) # "Canis familiaris"
print(miles.species) # "Canis familiaris"

# you didn't change the shared class property; 
# instead, you created a new, unique instance attribute that lives only on `buddy`
buddy.species = "random"
print(buddy.species)
print(miles.species)

# This changes the class property
Dog.species = "new"
miles_new = Dog("Miles_new", 4)
print(miles_new.species) # new
print(miles.species) # new

# -----------------------
# Objects can also contain methods. Methods in objects are functions that belong to the object.

import random
class Playlist:
  def __init__(self, name):
    self.name = name
    self.songs = []

  def add_song(self, song):
    self.songs.append(song)
    print(f"Added: {song}")

  def remove_song(self, song):
    if song in self.songs:
      self.songs.remove(song)
      print(f"Removed: {song}")

  def show_songs(self):
    print(f"Playlist '{self.name}':")
    for song in self.songs:
      print(f"- {song}")

  def get_random_song(self):
    if len(self.songs) == 0:
      return ""

    idx = random.randint(0, len(self.songs)-1)
    return self.songs[idx]

my_playlist = Playlist("Favorites")
print(my_playlist.get_random_song())
my_playlist.add_song("Bohemian Rhapsody")
my_playlist.add_song("Stairway to Heaven")
my_playlist.show_songs()
print(my_playlist.get_random_song())
