import random

templates = [
    """It was about {0} {1} ago when I arrived at the hospital in a {2}. The hospital is a/an {3} place, there are a lot of {4} {5} here. There are nurses here who have {6} {7}. If someone wants to come into my room I told them that they have to {8} first.  I’ve decorated my room with {9} {10}. Today I talked to a doctor and they were wearing a {11} on their {12}. I heard that all doctors {13} {14} every day for breakfast. The most {15} thing about being in the hospital is the {16} {17}! """,
    """This weekend I am going camping with {0}. I packed my lantern, sleeping bag, and {1}. I am so {2} to {3} in a tent. I am {4} we might see a(n) {5}, I hear they’re kind of dangerous. While we’re camping, we are going to hike, fish, and {6}. I have heard that the {7} lake is great for {8}. Then we will {9} hike through the forest for {10} {11}. If I see a {12} {13} while hiking, I am going to bring it home as a pet! At night we will tell {14} {15} stories and roast {16} around the campfire!! """,
    """Dear {0}, I am writing to you from a {1} castle in an enchanted forest. I found myself here one day after going for a ride on a {2} {3} in {4}. There are {5} {6} and {7} {8} here! In the {9} there is a pool full of {10}. I fall asleep each night on a {11} of {12} and dream of {13} {14}. It feels as though I have lived here for {15} {16}. I hope one day you can visit, although the only way to get here now is {17} on a {18} {19}!!"""
]

prompts = [
    ["Number", "Measure of time", "Mode of Transportation", 
     "Adjective", "Adjective2", "Noun", "Color", "Part of the Body", "Verb",
    "Number2", "Noun2", "Noun3", " Part of the Body 2", "Verb", "Noun4", "Adjective3", 
    "Silly Word", "Noun"],

    ["Proper Noun (Person’s Name)", "Noun", "Adjective (Feeling)", "Verb", "Adjective (Feeling) 2", 
    "Animal", "Verb2", "Color", "Verb (ending in ing)", "Adverb (ending in ly)", 
    "Number", "Measure of Time", "Color", "Animal", "Number", "Silly Word", "Noun2"],

    ["Proper Noun (Person’s Name)", "Adjective", "Color", "Animal",
    "Place", "Adjective2", "Magical Creature (Plural)",
    "Adjective3", "Magical Creature (Plural)2", "Room in a House",
    "Noun", "Noun2", "Noun(Plural)3", "Adjective4", "Noun (Plural)4", 
    "Number", "Measure of time", "Verb (ending in ing)", "Adjective5", "Noun5"]
]

print("Select a template (1, 2, 3) or enter 'r' for random selection:")
while True:
    choice = input("Your choice: ").strip()

    if choice.lower() == 'r':
        index = random.randint(0, len(templates) - 1)
        break

    if choice.isdigit():
        num = int(choice)
        if 1 <= num <= len(templates):
            index = num - 1
            break

    print("Invalid choice. Please enter 1, 2, 3 or 'r'.")

if choice.lower() == 'r':
    index = random.randint(0, len(templates) - 1)
else:
    index = int(choice) - 1

selected_template = templates[index]
selected_prompts = prompts[index]

user_words = []
for p in selected_prompts:
   while True:
        word = input(f"Type {p}: ").strip()

        if word == "":
            print("Input cannot be empty")
            continue

        if "Number" in p:
            if not word.isdigit():
                print("Please enter a valid number")
                continue

        elif not word.replace(" ", "").isalpha():
            print("Please use letters only (no numbers)")
            continue

        user_words.append(word)
        break
story = selected_template.format(*user_words)
print("\n--- Your story ---\n")
print(story)