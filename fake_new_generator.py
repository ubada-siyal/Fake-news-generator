# Fake news Generator

import random

while True :
        
    subjects = [
        "Cristiano Ronaldo",
        "Elon Musk",
        "MrBeast",
        "Tom Holland",
        "Lionel Messi",
        "Spider-Man",
        "A famous Pakistani chef",
        "A confused programmer",
        "A mysterious billionaire",
        "A university student"
    ]

    actions = [
        "spotted riding",
        "seen fighting",
        "caught dancing with",
        "found sleeping on",
        "seen buying",
        "caught running away from",
        "spotted cooking",
        "seen arguing with",
        "found hiding inside",
        "caught playing football with"
    ]

    places_or_things = [
        "a buffalo in New York",
        "a giant chicken",
        "a robot in Dubai",
        "a dinosaur at a shopping mall",
        "a flying car",
        "a goat on a university campus",
        "a mysterious spaceship",
        "a camel in London",
        "a talking parrot",
        "a giant burger in Islamabad"
    ]

    #Create a random choice

    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    # Print the Fake news using F - String

    print(f" Braking News : {subject} {action} {places_or_thing} ")

    ask_to_print_again = input("Do you want to generate again ? (yes/No) : ").lower()

    if ask_to_print_again == "no":
        break