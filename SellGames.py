# importing 
import random
import time

# data
GoodReviews = 0
BadReviews = 0
cost = "10$"
GameTypes = ["Horror", "VR", "obby", "Tower defense"] 
game = random.choice(GameTypes) # from GameTypes get a type randomly
IsFired = False
money = 0
FunValue = 0.20 # has 20% chance!

# functions to use
def Good_Reviews():
    global GoodReviews
    print("you got a good review")
    GoodReviews += 1

def Bad_Reviews():
    global BadReviews
    print("you got a bad review")
    BadReviews += 1

def Fired():
    print("you got fired! oh no")
    IsFired = True
    return IsFired

# starting
# my way is doing small amount and test
print("hello player!")
print("your game cost", cost)
print("and your game type is", game)
time.sleep(1)
print("you need to name your game!")
name = input("name:")
print(name,"that is a good name!")
time.sleep(2.2)
print("there someone!")
talks = ["i will buy it", "is bad!"]
talk = random.choice(talks) # random from talk
print("he said:", talk)

if talk == "i will buy it":
    print("he liked it! and bought it")
    money += 10
    Good_Reviews()

if talk == "is bad!":
    print("he did not like it oh no")
    Bad_Reviews()

print("you now have", money, "money!")
time.sleep(2.5)
print("there another one")
talks_ = ["how much does this cost?", "what is this"]
talk_ = random.choice(talks_)
msg_ = input(talk_).strip() # talks to the player

# talking
if talk_ == "how much does this cost?":
    if msg_ == cost:
        print("thank you, gonna buy it!")
        Good_Reviews()
        money += 10
        # if it not is the cost
    else:
        print("THAT A LIE it costs", cost)
        Bad_Reviews()

if talk_ == "what is this":
    if msg_ == game:
        print("i like", game, "i will buy this!")
        Good_Reviews()
        money += 10
    else:
        print("THAT A LIE IT IS", game.upper())
        Bad_Reviews()

print("you now have", money, "money! wow")
time.sleep(2.5)
print("the last one!")
t = input("rich: can i buy this shop?")

# if you say yes
if t == "yes".strip():
    print("thank you")
    money -= 20
    Fired()
    print("YOU GOT FIRED AND now you have", money)
    Bad_Reviews()

# if you say no
if t == "no".strip():
    print("you said no!")
    money += 10
    time.sleep(1)
    print("scammer: oh man..")
    print(name, "now can always live on!")
    Good_Reviews()

if BadReviews >= 3:
    print("boss: you got fired from", name)
    Fired()

if GoodReviews >= 3:
    print("boss: you now a CO-BOSS for", name)

# rare event
if random.random() < FunValue:
    print("everyone hates", name, "now!")
    Fired()
