import turtle
import random
import math

# ================== EKRAN ==================
screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.title("Tıklama Oyunu")
screen.tracer(0)

# ================== YAZI ==================
pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.color("white")

# ================== HEDEF ==================
target = turtle.Turtle()
target.shape("circle")
target.color("cyan")
target.penup()
target.speed(0)

# ================== DEĞİŞKENLER ==================
score = 0
combo = 0
level = 1
time_left = 15
running = False

last_x = 0
last_y = 0

# ================== FONKSİYONLAR ==================
def random_pos():
    x = random.randint(-350, 350)
    y = random.randint(-250, 250)
    target.goto(x, y)

def draw_ui():
    pen.clear()
    pen.goto(-380, 260)
    pen.write(f"Skor: {score}", font=("Arial", 14, "bold"))
    pen.goto(-380, 230)
    pen.write(f"Combo: x{combo}", font=("Arial", 14, "bold"))
    pen.goto(200, 260)
    pen.write(f"Süre: {time_left}", font=("Arial", 14, "bold"))
    pen.goto(0, 260)
    pen.write(f"Seviye: {level}", align="center", font=("Arial", 14, "bold"))

def move_target():
    if not running:
        return

    dx = target.xcor() - last_x
    dy = target.ycor() - last_y
    dist = math.hypot(dx, dy)

    if dist < 150:
        angle = math.atan2(dy, dx)
        target.setx(target.xcor() + math.cos(angle) * 40)
        target.sety(target.ycor() + math.sin(angle) * 40)

    screen.update()
    screen.ontimer(move_target, max(100, 600 - level * 80))

def click_screen(x, y):
    global score, combo, last_x, last_y

    if not running:
        return

    last_x, last_y = x, y

    dist = math.hypot(x - target.xcor(), y - target.ycor())
    if dist < 20:
        combo += 1
        score += 1 + combo
        random_pos()
    else:
        combo = 0

    draw_ui()

def countdown():
    global time_left, level

    if not running:
        return

    time_left -= 1
    draw_ui()

    if time_left <= 0:
        level += 1
        time_left = 15
        random_pos()

    screen.ontimer(countdown, 1000)

# ================== OYUN ==================
def start_game():
    global score, combo, level, time_left, running

    score = 0
    combo = 0
    level = 1
    time_left = 15
    running = True

    pen.clear()
    target.showturtle()
    random_pos()

    screen.onclick(click_screen)
    draw_ui()
    countdown()
    move_target()

def menu():
    screen.clear()
    screen.bgcolor("black")

    pen.goto(0, 50)
    pen.write("TIKLAMA OYUNU",
              align="center",
              font=("Arial", 28, "bold"))

    pen.goto(0, -10)
    pen.write("BAŞLAMAK İÇİN TIKLA",
              align="center",
              font=("Arial", 16, "bold"))

    def menu_click(x, y):
        start_game()

    screen.onclick(menu_click)

# ================== BAŞLAT ==================
menu()
screen.mainloop()
