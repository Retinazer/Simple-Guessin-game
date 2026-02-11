# 5 Letter guessing game
import random
import webbrowser

urlT = "https://en.wikipedia.org/wiki/Tight"
urlB = "https://en.wikipedia.org/wiki/Ball_(disambiguation)"
urlC = "https://en.wikipedia.org/wiki/Chips"
urlC2 = "https://en.wikipedia.org/wiki/Cooks_(surname)"
urlW = "https://en.wikipedia.org/wiki/Tom_Wolfe"

words = ["Balls", "Tight", "Chips", "Cooks", "Wowze"]
word = random.choice(words)
print("_ _ _ _ _")

def hint() :
    if word == "Balls" :
        print("Bit round")
    elif word == "Tight" :
        print("That one video with popcorners")
    elif word == "Chips" :
        print("Popcorners")
    elif word == "Cooks" :
        print("The act of making food")
    elif word == "Wowze" :
        print("In disbelief like wowwwwwwww")
        return word
    
hint()

print("Answer :")
answer = str(input())

def answers() :
    if word == "Balls" and answer == "Balls" or answer == "balls" :
        print("That is correct")
        webbrowser.open(urlT)
    elif word == "Tight" and answer == "Tight" or answer == "tight" :
        print("That is correct")
        webbrowser.open(urlT)
    elif word == "Chips" and answer == "Chips" or answer == "chips" :
        print("That is correct")
        webbrowser.open(urlC)
    elif word == "Wowze" and answer == "Wowze" or answer == "wowze":
        webbrowser.open(urlW)
        print("That is correct")
    elif word == "Cooks" and answer == "Cooks" or answer == "cooks" :
        print("That is correct")
        webbrowser.open(urlC2)
    else : 
        print("Thats a shame, not quite")
        answer 

answers()

