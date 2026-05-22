import random
from animals_data import animals

def select_animal():
    animal = random.choice(list(animals.keys()))
    return animal