import random
subjects = [
    "Scientists",
    "Researchers",
    "Experts",
    "Doctors",
    "Engineers",
    "Teachers",
    "Artists",
    "Writers",
    "Musicians",
    "Athletes",

]
actions=[
    "discover",
    "create",
    "invent",
    "analyze",
    "design",
    "explore",
    "develop",
    "study",
    "improve",
    "transform",
    "celebrates",
]
places_or_things=[
    "new technology",
    "ancient ruins",
    "the universe",
    "a groundbreaking study",
    "a revolutionary product",
    "a hidden talent",
    "a secret recipe",
    "a lost civilization",
    "a rare phenomenon",
    "a famous landmark",
    "a plate of samosas",
    "inside a parliament",
    "in a haunted house",
    ]
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)
    headline = f"Breaking News:{subject} {action} {place_or_thing}"
    print("\n"+headline+"\n")
    user_input = input("Do you want to generate another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        break


print("\n thank you for using the Fake Headline Generator!\n")
