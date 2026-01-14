import random
import time

jokes = [
    "Why don’t scientists trust atoms? Because they make up everything.",
    "I told my computer I needed a break, and it said: 'No problem — I’ll go to sleep.'",
    "Why did the scarecrow win an award? Because he was outstanding in his field.",
    "I tried to catch fog yesterday. Mist.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "I asked my dog what’s two minus two. He said nothing.",
    "Why don’t skeletons fight each other? They don’t have the guts.",
    "Parallel lines have so much in common. It’s a shame they’ll never meet.",
    "Why did the bicycle fall over? Because it was two-tired.",
    "I told my wife she was drawing her eyebrows too high. She looked surprised.",
    "Why can’t your nose be 12 inches long? Because then it would be a foot.",
    "I’m reading a book on anti-gravity. It’s impossible to put down.",
    "Why did the math book look sad? Because it had too many problems.",
    "I would tell you a construction joke, but I’m still working on it.",
    "Why don’t eggs tell jokes? They’d crack each other up.",
    "I used to play piano by ear, but now I use my hands.",
    "Why did the coffee file a police report? It got mugged.",
    "I asked the librarian if the library had books on paranoia. She whispered, 'They’re right behind you.'",
    "Why did the golfer bring two pairs of pants? In case he got a hole in one.",
    "I tried to organize a hide and seek competition, but good players are hard to find.",
    "Why don’t oysters donate to charity? Because they’re shellfish.",
    "I told my boss three companies were after me. Turns out it was the electric, water, and gas companies.",
    "Why did the tomato turn red? Because it saw the salad dressing.",
    "I bought some shoes from a drug dealer. I don’t know what he laced them with, but I’ve been tripping all day.",
    "Why did the computer go to therapy? It had too many bytes of emotional baggage.",
    "I once got fired from a calendar factory. All I did was take a day off.",
    "Why did the chicken join a band? Because it had the drumsticks.",
    "I tried to be a baker, but I couldn’t make enough dough.",
    "Why don’t programmers like nature? Too many bugs.",
    "I told my friend she drew her eyeliner too thick. She didn’t see the point.",
    "Why did the picture go to jail? Because it was framed.",
    "I’m on a seafood diet. I see food and I eat it.",
    "Why did the stadium get hot after the game? All the fans left.",
    "I tried to write a joke about time travel, but you didn’t like it.",
    "Why did the belt get arrested? For holding up a pair of pants.",
    "I asked my phone for a joke. It said: 'Look in the mirror.'",
    "Why did the music teacher go to jail? For fingering a minor.",
    "I tried to learn how to skateboard, but I kept falling for it.",
    "Why did the computer cross the road? To process the other side.",
    "I told a joke about UDP… but I’m not sure you got it.",
    "Why did the cookie go to the doctor? Because it felt crummy.",
    "I once knew a guy who collected candy canes. They were all in mint condition.",
    "Why did the man put his money in the freezer? He wanted cold hard cash.",
    "I tried to play chess with my dog, but he kept eating the pieces.",
    "Why did the elevator get promoted? It was really moving up in the world.",
    "I told my plants a joke. They laughed so hard they wet their plants.",
    "Why did the developer go broke? Because he used up all his cache.",
    "I don’t trust stairs. They’re always up to something.",
    "Why did the notebook go to school? To improve its notes."
]

while True:
    start = input("Do you want some jokes? y/n: ").lower()
    if start == "y":
        while True:
            try:
                timewanted = int(input("How often would you like a joke? (in seconds): "))

                # Make a copy and shuffle
                jokes_copy = jokes.copy()
                random.shuffle(jokes_copy)

                # Go through each joke once
                for joke in jokes_copy:
                    print(joke)
                    time.sleep(timewanted)

                print("All jokes have been told! Exiting.")
                break

            except ValueError:
                print("Invalid input, please enter a number.")

    elif start == "n":
        print("Thank you for your time. Goodbye!")
        break

    else:
        print("Invalid Input, please enter 'y' or 'n'.")






















