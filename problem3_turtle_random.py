import turtle
import random
 # Demande a l'utilisateur un nomnre entier

N = int(input("Entre un nombre entier N (la valeur entre 0 et 9) : "))

# Configuration de l'ecran

screen = turtle.Screen()
screen.title("Dessin de façon aleatoir avec Turtel")
turtle.speed(0)

# 
def dessiner_un_carre(taille):
    for i in range(4):
        turtle.forward(taille)
        turtle.right(90)


def dessiner_un_triangle(taille):
    for i in range(3):
        turtle.forward(taille)
        turtle.left(120)

def dessiner_un_cercle(taille):
    turtle.circle(taille)


for i in range(N):
    taille = random.randint(50, 400)

    r = random.random()
    g = random.random()
    b = random.random()
    turtle.pencolor(r, g, b)


    x = random.randint(-300, 300)
    y = random.randint(-300, 300)
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()


forme = random.choice(['carre', 'triangle', 'cercle'])
if forme == 'carre':
    dessiner_un_carre(taille)
elif forme == 'triangle':
    dessiner_un_triangle(taille)
else:
    dessiner_un_cercle (taille // 2)

turtle.done()