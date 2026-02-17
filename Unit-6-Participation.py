"""
6-8. Pets: Make several dictionaries, where each dictionary represents a different pet. In each dictionary, include the kind of animal and the owner’s name. Store these dictionaries in a list called pets. Next, loop through your list and as you do, print everything you know about each pet.
"""
#4 total pets
pet_1 = {
    "type": "dog",
    "owner": "Sam"
}

pet_2 = {
    "type": "cat",
    "owner": "Paul"
}

pet_3 = {
    "type": "bird",
    "owner": "Nina"
}

pet_4 = {
    "type": "snake",
    "owner": "Philip"
}

pets: list = [pet_1, pet_2, pet_3, pet_4]
for pet in pets:
    print(f"{pet}")