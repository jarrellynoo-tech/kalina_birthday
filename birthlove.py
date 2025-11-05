import math
import random
import time
from turtle import *

def hearta(k):
    return 15*math.sin(k)**3

def heartb(k):
    return 12*math.cos(k)-5*math.cos(2*k)-2*math.cos(3*k)-math.cos(4*k)

speed(0)
bgcolor("black")
color("red")

text = Turtle()
text.hideturtle()
text.color("white")
text.penup()
text.goto(-360, -230)
font = ("Times New Roman", 18, "italic")

spr = Turtle()
spr.hideturtle()
spr.penup()

message = [
"Today's your special day, but honestly, everyday with you already feels special,",
"i still catch myself wondering, how did i get so lucky to have you?",
"Thank you for being you, for being so patient with me, so understanding me,",
"for always cheering me on, for making me feel better than before",
"even when i feel like everything's falling apart.",
"Kamu itu bener-bener kayak nya hadiah tuhan buat aku,",
"aku gabisa berkata-kata lagi, aku udah terlalu bersyukur punya kamu sekarang.",
"But i do promise I'll be here, with you, through it all.",
"On your birthday, i just want to you happy, really happy,",
"you deserve that, and so much more.",
"Let's keep growing together honeyy, no rush just side by side.",
"I love you, more than words can say.",
"-love, kii"
]

msg_index = 0
char_index = 0

for i in range(1500):
    goto(hearta(i)*20,heartb(i)*20)
    for j in range(5):
        color("red")
        goto(0,0)

    if msg_index < len(message):
        if char_index < len(message[msg_index]):
            text.write(message[msg_index][char_index], font=font)
            x, y = text.position()
            text.goto(x + 10, y)
            char_index += 1
        else:
            msg_index += 1
            char_index = 0
            if msg_index < len(message):
                text.goto(-360, text.ycor() - 30)

for s in spr_positions:
    s[1] += s[2]
    if s[1] > 200:
        s[0] = random.randint(-300, 300)
        s[1] = -260
    spr.goto(s[0], s[1])
    spr.dot(random.randint(2, 5), "#ff4d4d")

    time.sleep(0.00)

done()
















