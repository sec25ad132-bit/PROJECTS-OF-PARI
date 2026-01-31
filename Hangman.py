import random

wlist = [
    "python", "apple", "banana", "orange", "grapes", "mango", "papaya", "guava", "peach", "pear",
    "plum", "cherry", "melon", "kiwi", "lemon", "lime", "apricot", "fig", "date", "coconut",
    "carrot", "potato", "tomato", "onion", "garlic", "ginger", "pepper", "spinach", "cabbage", "lettuce",
    "broccoli", "cauliflower", "pumpkin", "radish", "beetroot", "cucumber", "brinjal", "okra", "celery", "turnip",
    "bread", "butter", "cheese", "milk", "curd", "yogurt", "coffee", "tea", "sugar", "honey",
    "biscuit", "cookie", "chocolate", "icecream", "noodles", "pasta", "pizza", "burger", "sandwich", "omelet",
    "rice", "wheat", "flour", "spices", "salt", "soup", "salad", "pickle", "jam", "sauce",
    "school", "college", "student", "teacher", "lesson", "subject", "science", "history", "geography", "english",
    "maths", "physics", "chemistry", "biology", "computer", "project", "homework", "exam", "result", "library",
    "mobile", "laptop", "tablet", "camera", "charger", "speaker", "headphone", "keyboard", "mouse", "monitor",
    "printer", "router", "network", "internet", "browser", "website", "software", "hardware", "program", "coding",
    "function", "variable", "string", "integer", "boolean", "compile", "execute", "debug", "syntax", "logic",
    "random", "system", "memory", "storage", "folder", "window", "screen", "button", "cursor", "scroll",
    "planet", "galaxy", "universe", "comet", "meteor", "rocket", "satellite", "spaceship", "gravity", "orbit",
    "ocean", "river", "forest", "desert", "mountain", "valley", "island", "beach", "waterfall", "volcano",
    "animal", "tiger", "lion", "elephant", "monkey", "giraffe", "zebra", "rabbit", "panda", "kangaroo",
    "dog", "cat", "horse", "donkey", "camel", "goat", "sheep", "cow", "buffalo", "chicken",
    "eagle", "parrot", "pigeon", "sparrow", "peacock", "owl", "shark", "whale", "dolphin", "octopus",
    "doctor", "engineer", "artist", "writer", "singer", "dancer", "actor", "chef", "pilot", "farmer",
    "police", "soldier", "driver", "builder", "tailor", "barber", "trainer", "player", "leader", "manager",
    "happy", "sad", "angry", "brave", "calm", "smart", "strong", "weak", "quiet", "loud",
    "bright", "dark", "clean", "dirty", "fresh", "sweet", "bitter", "spicy", "salty", "sour",
    "morning", "evening", "night", "summer", "winter", "spring", "autumn", "season", "weather", "rainy",
    "cloudy", "stormy", "sunny", "windy", "thunder", "lightning", "holiday", "festival", "birthday", "party",
    "friend", "family", "mother", "father", "brother", "sister", "uncle", "aunt", "cousin", "grandma",
    "market", "shop", "store", "money", "wallet", "ticket", "travel", "journey", "train", "flight",
    "station", "airport", "hotel", "temple", "church", "mosque", "museum", "garden", "playground", "stadium",
    "cricket", "football", "hockey", "tennis", "badminton", "volleyball", "kabaddi", "boxing", "chess", "carrom",
    "movie", "cinema", "music", "guitar", "piano", "drums", "dance", "poetry", "story", "novel",
    "mirror", "pillow", "blanket", "curtain", "window", "door", "kitchen", "bedroom", "bathroom", "balcony",
    "clock", "watch", "bottle", "bucket", "towel", "soap", "shampoo", "comb", "brush", "basket",
    "street", "city", "village", "country", "nation", "capital", "border", "bridge", "tunnel", "highway",
    "signal", "traffic", "vehicle", "car", "bus", "truck", "cycle", "bike", "scooter", "helmet"
]

w = random.choice(wlist)

g = []          # guessed letters
wg = 0          # wrong guesses
mx = 6          # max wrong guesses

stg = [
    """
     -----
     |   |
         |
         |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
         |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    --------
    """
]

print("Welcome to Hangman.")
print("Guess the word one letter at a time.")
print("You have 6 wrong guesses.\n")

while wg < mx:
    print(stg[wg])

    dw = ""
    for ch in w:
        if ch in g:
            dw += ch + " "
        else:
            dw += "_ "

    print("Word:", dw.strip())
    print("Guessed:", " ".join(g))
    print("Wrong left:", mx - wg)

    if "_" not in dw:
        print("\nYou got it. The word was:", w)
        break

    x = input("\nEnter a letter: ").lower()

    if len(x) != 1 or not x.isalpha():
        print("Enter only one letter.")
        continue

    if x in g:
        print("You already guessed that letter.")
        continue

    g.append(x)

    if x in w:
        print("Correct.")
    else:
        wg += 1
        print("Wrong.")

if wg == mx:
    print(stg[wg])
    print("\nGame over. You ran out of guesses.")
    print("The word was:", w)

