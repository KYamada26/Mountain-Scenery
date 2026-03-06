
# imports
import turtle as trtl
import random

# set up
painter = trtl.Turtle()
painter.speed(0)
painter.hideturtle()

t = trtl.Turtle()
t.speed(0)
t.hideturtle()

drawing_window = trtl.Screen()
drawing_window.setup(900, 700)
drawing_window.title("Mountain Scenery (click to change time of day)")
drawing_window.colormode(255)

trtl.tracer(0, 0)

left_side = -450
right_side = 450
top_side = 350
bottom_side = -350

scene_state = 0



# funcitons
def draw_sunset_gradient():
    top_color_r = 148
    top_color_g = 172
    top_color_b = 218

    bottom_color_r = 242
    bottom_color_g = 220
    bottom_color_b = 180

    t.pensize(1)
    t.penup()

    # Draw sky gradient
    for y in range(top_side, 60, -1):
        progress = (top_side - y) / (top_side - 60)

        current_r = top_color_r + (bottom_color_r - top_color_r) * progress
        current_g = top_color_g + (bottom_color_g - top_color_g) * progress
        current_b = top_color_b + (bottom_color_b - top_color_b) * progress

        if current_r < 0: current_r = 0
        if current_r > 255: current_r = 255
        if current_g < 0: current_g = 0
        if current_g > 255: current_g = 255
        if current_b < 0: current_b = 0
        if current_b > 255: current_b = 255

        t.pencolor(int(current_r), int(current_g), int(current_b))
        t.goto(left_side, y)
        t.setheading(0)
        t.pendown()
        t.forward(900)
        t.penup()

    # Draw sand/beach gradient
    ocean_top_r = 244
    ocean_top_g = 222
    ocean_top_b = 182

    ocean_bottom_r = 255
    ocean_bottom_g = 178
    ocean_bottom_b = 52

    beach_bottom = -210

    for y in range(60, beach_bottom, -1):
        progress = (60 - y) / (60 - beach_bottom)

        current_r = ocean_top_r + (ocean_bottom_r - ocean_top_r) * progress
        current_g = ocean_top_g + (ocean_bottom_g - ocean_top_g) * progress
        current_b = ocean_top_b + (ocean_bottom_b - ocean_top_b) * progress

        if current_r < 0: current_r = 0
        if current_r > 255: current_r = 255
        if current_g < 0: current_g = 0
        if current_g > 255: current_g = 255
        if current_b < 0: current_b = 0
        if current_b > 255: current_b = 255

        t.pencolor(int(current_r), int(current_g), int(current_b))
        t.goto(left_side, y)
        t.setheading(0)
        t.pendown()
        t.forward(900)
        t.penup()


def draw_night_gradient():
    top_color_r = 10
    top_color_g = 14
    top_color_b = 52

    bottom_color_r = 62
    bottom_color_g = 72
    bottom_color_b = 135

    t.pensize(1)
    t.penup()

    # Draw sky gradient
    for y in range(top_side, 60, -1):
        progress = (top_side - y) / (top_side - 60)

        current_r = top_color_r + (bottom_color_r - top_color_r) * progress
        current_g = top_color_g + (bottom_color_g - top_color_g) * progress
        current_b = top_color_b + (bottom_color_b - top_color_b) * progress

        if current_r < 0: current_r = 0
        if current_r > 255: current_r = 255
        if current_g < 0: current_g = 0
        if current_g > 255: current_g = 255
        if current_b < 0: current_b = 0
        if current_b > 255: current_b = 255

        t.pencolor(int(current_r), int(current_g), int(current_b))
        t.goto(left_side, y)
        t.setheading(0)
        t.pendown()
        t.forward(900)
        t.penup()

    # Draw lower night gradient
    ocean_top_r = 38
    ocean_top_g = 48
    ocean_top_b = 108

    ocean_bottom_r = 12
    ocean_bottom_g = 18
    ocean_bottom_b = 62

    beach_bottom = -210

    for y in range(60, beach_bottom, -1):
        progress = (60 - y) / (60 - beach_bottom)

        current_r = ocean_top_r + (ocean_bottom_r - ocean_top_r) * progress
        current_g = ocean_top_g + (ocean_bottom_g - ocean_top_g) * progress
        current_b = ocean_top_b + (ocean_bottom_b - ocean_top_b) * progress

        if current_r < 0: current_r = 0
        if current_r > 255: current_r = 255
        if current_g < 0: current_g = 0
        if current_g > 255: current_g = 255
        if current_b < 0: current_b = 0
        if current_b > 255: current_b = 255

        t.pencolor(int(current_r), int(current_g), int(current_b))
        t.goto(left_side, y)
        t.setheading(0)
        t.pendown()
        t.forward(900)
        t.penup()


def draw_bird(x, y):
    t.pencolor(40, 40, 40)
    t.pensize(2)

    t.penup()
    t.goto(x, y)
    t.setheading(20)
    t.pendown()
    t.forward(10)

    t.penup()
    t.goto(x, y)
    t.setheading(160)
    t.pendown()
    t.forward(10)
    t.penup()


def draw_sun():
    # outer glow
    t.goto(-116, -171)
    t.setheading(0)
    t.pendown()
    t.pencolor(255, 178, 65)
    t.fillcolor(255, 178, 65)
    t.begin_fill()
    t.circle(36)
    t.end_fill()
    t.penup()

    # main sun
    t.goto(-110, -165)
    t.pendown()
    t.pencolor(255, 196, 92)
    t.fillcolor(255, 196, 92)
    t.begin_fill()
    t.circle(30)
    t.end_fill()
    t.penup()

    # inner part
    t.goto(-102, -157)
    t.pendown()
    t.pencolor(255, 222, 128)
    t.fillcolor(255, 222, 128)
    t.begin_fill()
    t.circle(21)
    t.end_fill()
    t.penup()


def draw_moon():
    # moon glow
    t.goto(-152, 63)
    t.setheading(0)
    t.pendown()
    t.pencolor(52, 60, 190)
    t.fillcolor(52, 60, 190)
    t.begin_fill()
    t.circle(82)
    t.end_fill()
    t.penup()

    t.goto(-142, 73)
    t.pendown()
    t.pencolor(88, 102, 228)
    t.fillcolor(88, 102, 228)
    t.begin_fill()
    t.circle(72)
    t.end_fill()
    t.penup()

    t.goto(-130, 85)
    t.pendown()
    t.pencolor(208, 222, 255)
    t.fillcolor(208, 222, 255)
    t.begin_fill()
    t.circle(58)
    t.end_fill()
    t.penup()

    # moon texture
    t.goto(-110, 108)
    t.pendown()
    t.pencolor(178, 194, 235)
    t.fillcolor(178, 194, 235)
    t.begin_fill()
    t.circle(12)
    t.end_fill()
    t.penup()

    t.goto(-150, 120)
    t.pendown()
    t.pencolor(178, 194, 235)
    t.fillcolor(178, 194, 235)
    t.begin_fill()
    t.circle(9)
    t.end_fill()
    t.penup()

    t.goto(-90, 92)
    t.pendown()
    t.pencolor(178, 194, 235)
    t.fillcolor(178, 194, 235)
    t.begin_fill()
    t.circle(8)
    t.end_fill()
    t.penup()


def draw_stars():
    for star_num in range(42):
        x = random.randint(left_side + 15, right_side - 15)
        y = random.randint(120, top_side - 15)
        size = random.randint(2, 4)

        t.penup()
        t.goto(x, y)
        t.pendown()
        t.pencolor(245, 242, 210)
        t.dot(size)
        t.penup()


def draw_firework(x, y, size, color_r, color_g, color_b):
    if size >= 60:
        ray_count = 30
        spark_count = 26
        dot_size = 6
    elif size >= 40:
        ray_count = 22
        spark_count = 16
        dot_size = 5
    else:
        ray_count = 14
        spark_count = 8
        dot_size = 4

    for line_num in range(ray_count):
        angle = line_num * (360 / ray_count)

        t.penup()
        t.goto(x, y)
        t.setheading(angle)
        t.pensize(2)
        t.pencolor(color_r, color_g, color_b)
        t.pendown()
        t.forward(size)
        t.penup()

        t.goto(x, y)
        t.setheading(angle)
        t.forward(size + 10)
        t.pencolor(min(255, color_r + 20), min(255, color_g + 20), min(255, color_b + 20))
        t.dot(dot_size)

    for spark_num in range(spark_count):
        angle = random.randint(0, 360)
        distance = random.randint(int(size * 0.65), int(size * 1.3))

        t.penup()
        t.goto(x, y)
        t.setheading(angle)
        t.forward(distance)
        t.pencolor(min(255, color_r + 35), min(255, color_g + 35), min(255, color_b + 35))
        t.dot(random.randint(3, 7))
        t.penup()

    t.goto(x, y)
    t.pencolor(255, 250, 220)
    t.dot(10)
    t.penup()


def draw_fireworks():
    # very large fireworks
    draw_firework(-370, 295, 88, 170, 185, 255)
    draw_firework(-110, 245, 110, 255, 170, 235)
    draw_firework(255, 290, 82, 255, 205, 120)

    # medium fireworks
    draw_firework(-255, 250, 50, 160, 180, 255)
    draw_firework(75, 215, 62, 215, 185, 255)
    draw_firework(395, 260, 42, 190, 210, 255)

    # smaller fireworks
    draw_firework(-445, 225, 26, 150, 170, 255)
    draw_firework(165, 185, 32, 255, 180, 220)
    draw_firework(435, 205, 24, 180, 205, 255)
    draw_firework(-30, 325, 22, 210, 190, 255)
    draw_firework(340, 170, 20, 170, 200, 255)

    # overlapping extra bursts
    draw_firework(-20, 155, 72, 190, 170, 255)
    draw_firework(125, 245, 28, 255, 185, 225)


def draw_clouds():
    for cloud_num in range(5):
        x = random.randint(left_side + 120, right_side - 120)
        y = random.randint(235, 315)
        cloud_size = random.randint(28, 45)

        t.pencolor(198, 221, 255)
        t.fillcolor(198, 221, 255)

        for circle_num in range(4):
            offset_x = random.randint(-cloud_size, cloud_size)
            offset_y = random.randint(-cloud_size // 3, cloud_size // 3) - 5
            radius = random.randint(cloud_size // 2, cloud_size)

            new_x = x + offset_x
            if new_x > right_side - 75: new_x = right_side - 75
            if new_x < left_side + 75: new_x = left_side + 75

            new_y = y + offset_y
            if new_y < 125: new_y = 125
            if new_y > top_side - 35: new_y = top_side - 35

            t.goto(new_x, new_y - radius)
            t.setheading(0)
            t.pendown()
            t.begin_fill()
            t.circle(radius)
            t.end_fill()
            t.penup()

        t.pencolor(255, 255, 255)
        t.fillcolor(255, 255, 255)

        for circle_num in range(4):
            offset_x = random.randint(-cloud_size, cloud_size)
            offset_y = random.randint(-cloud_size // 3, cloud_size // 3)
            radius = random.randint(cloud_size // 2, cloud_size)

            new_x = x + offset_x
            if new_x > right_side - 75: new_x = right_side - 75
            if new_x < left_side + 75: new_x = left_side + 75

            new_y = y + offset_y
            if new_y < 125: new_y = 125
            if new_y > top_side - 35: new_y = top_side - 35

            t.goto(new_x, new_y - radius)
            t.setheading(0)
            t.pendown()
            t.begin_fill()
            t.circle(radius)
            t.end_fill()
            t.penup()


def draw_ground():
    painter.penup()
    painter.pensize(1)
    painter.pencolor(42, 92, 50)
    painter.fillcolor(42, 92, 50)
    painter.goto(-450, -350)
    painter.begin_fill()
    painter.pendown()
    painter.goto(450, -350)
    painter.goto(450, -210)
    painter.goto(-450, -210)
    painter.goto(-450, -350)
    painter.end_fill()

def draw_pagoda_building():
    painter.penup()
    painter.pensize(1)
    painter.pencolor(12, 12, 18)
    painter.fillcolor(12, 12, 18)

    # base body
    painter.goto(-150, -210)
    painter.begin_fill()
    painter.goto(-150, -150)
    painter.goto(-55, -150)
    painter.goto(-55, -210)
    painter.goto(-150, -210)
    painter.end_fill()

    # middle body
    painter.goto(-138, -150)
    painter.begin_fill()
    painter.goto(-138, -103)
    painter.goto(-68, -103)
    painter.goto(-68, -150)
    painter.goto(-138, -150)
    painter.end_fill()

    # upper body
    painter.goto(-128, -103)
    painter.begin_fill()
    painter.goto(-128, -63)
    painter.goto(-78, -63)
    painter.goto(-78, -103)
    painter.goto(-128, -103)
    painter.end_fill()

    # top body
    painter.goto(-120, -63)
    painter.begin_fill()
    painter.goto(-120, -28)
    painter.goto(-86, -28)
    painter.goto(-86, -63)
    painter.goto(-120, -63)
    painter.end_fill()

    # roof 1
    painter.goto(-172, -150)
    painter.begin_fill()
    painter.goto(-158, -137)
    painter.goto(-40, -137)
    painter.goto(-26, -150)
    painter.goto(-70, -150)
    painter.goto(-78, -156)
    painter.goto(-120, -156)
    painter.goto(-128, -150)
    painter.goto(-172, -150)
    painter.end_fill()

    # roof 2
    painter.goto(-158, -103)
    painter.begin_fill()
    painter.goto(-146, -91)
    painter.goto(-60, -91)
    painter.goto(-48, -103)
    painter.goto(-82, -103)
    painter.goto(-88, -108)
    painter.goto(-118, -108)
    painter.goto(-124, -103)
    painter.goto(-158, -103)
    painter.end_fill()

    # roof 3
    painter.goto(-146, -63)
    painter.begin_fill()
    painter.goto(-136, -53)
    painter.goto(-70, -53)
    painter.goto(-60, -63)
    painter.goto(-86, -63)
    painter.goto(-91, -67)
    painter.goto(-115, -67)
    painter.goto(-120, -63)
    painter.goto(-146, -63)
    painter.end_fill()

    # roof 4
    painter.goto(-136, -28)
    painter.begin_fill()
    painter.goto(-128, -19)
    painter.goto(-78, -19)
    painter.goto(-70, -28)
    painter.goto(-90, -28)
    painter.goto(-94, -31)
    painter.goto(-112, -31)
    painter.goto(-116, -28)
    painter.goto(-136, -28)
    painter.end_fill()

    # top spear
    painter.goto(-104, -19)
    painter.begin_fill()
    painter.goto(-104, 12)
    painter.goto(-100, 12)
    painter.goto(-100, -19)
    painter.goto(-104, -19)
    painter.end_fill()

    painter.goto(-110, 12)
    painter.begin_fill()
    painter.goto(-102, 24)
    painter.goto(-94, 12)
    painter.goto(-110, 12)
    painter.end_fill()


def draw_left_mountain(): # day mountain
    painter.penup()
    painter.pensize(1)
    painter.pencolor(120, 186, 84)
    painter.fillcolor(120, 186, 84)
    painter.goto(-550, -450)
    painter.begin_fill()
    painter.pendown()
    painter.setheading(65)
    for side in range(2):
        painter.forward(600)
        painter.right(130)
    painter.end_fill()


def draw_left_snow(): # day peak
    painter.penup()
    painter.pensize(1)
    painter.pencolor(200,215,235)
    painter.fillcolor(200,215,235)
    painter.goto(-338.5, 3)
    painter.begin_fill()
    painter.pendown()
    painter.setheading(65)
    for side in range(2):
        painter.forward(100)
        painter.right(130)
    painter.end_fill()

def draw_left_mountain_night(): # night mountain
    painter.penup()
    painter.pensize(1)
    painter.pencolor(82, 132, 68)
    painter.fillcolor(82, 132, 68)
    painter.goto(-550, -450)
    painter.begin_fill()
    painter.pendown()
    painter.setheading(65)
    for side in range(2):
        painter.forward(600)
        painter.right(130)
    painter.end_fill()


def draw_left_snow_night(): # night peak
    painter.penup()
    painter.pensize(1)
    painter.pencolor(178,186,188)
    painter.fillcolor(178,186,188)
    painter.goto(-338.5, 3)
    painter.begin_fill()
    painter.pendown()
    painter.setheading(65)
    for side in range(2):
        painter.forward(100)
        painter.right(130)
    painter.end_fill()


def draw_lake():
    t.penup()
    t.setheading(0)
    t.goto(-60, -330)
    t.shape("circle")
    t.pencolor(110, 138, 205)
    t.fillcolor(110, 138, 205)
    t.shapesize(9, 22, 1)
    t.stamp()


def draw_rocks():
    t.shape("circle")
    t.pencolor(96, 96, 106)
    t.fillcolor(96, 96, 106)

    t.goto(-250, -300)
    t.shapesize(1.5, 1.2, 1)
    t.stamp()

    t.goto(-230, -310)
    t.shapesize(1.1, 1.0, 1)
    t.stamp()

    t.goto(-85, -308)
    t.shapesize(0.9, 0.9, 1)
    t.stamp()

    t.goto(-65, -300)
    t.shapesize(1.1, 1.0, 1)
    t.stamp()


def draw_right_mountain():
    painter.penup()
    painter.pensize(1)
    painter.pencolor(120, 186, 84)
    painter.fillcolor(120, 186, 84)
    painter.goto(-100, -450)
    painter.begin_fill()
    painter.pendown()
    painter.setheading(65)
    for side in range(2):
        painter.forward(800)
        painter.right(130)
    painter.end_fill()



def draw_right_snow(): # day peak
    painter.penup()
    painter.pensize(1)
    painter.pencolor(200,215,235)
    painter.fillcolor(200,215,235)
    painter.goto(153, 93)
    painter.begin_fill()
    painter.pendown()
    painter.setheading(65)
    for side in range(2):
        painter.forward(200)
        painter.right(130)
    painter.end_fill()

def draw_right_mountain_night(): # night mountain
    painter.penup()
    painter.pensize(1)
    painter.pencolor(82, 132, 68)
    painter.fillcolor(82, 132, 68)
    painter.goto(-100, -450)
    painter.begin_fill()
    painter.pendown()
    painter.setheading(65)
    for side in range(2):
        painter.forward(800)
        painter.right(130)
    painter.end_fill()


def draw_right_snow_night(): # night peak
    painter.penup()
    painter.pensize(1)
    painter.pencolor(178,186,188)
    painter.fillcolor(178,186,188)
    painter.goto(153, 93)
    painter.begin_fill()
    painter.pendown()
    painter.setheading(65)
    for side in range(2):
        painter.forward(200)
        painter.right(130)
    painter.end_fill()


def draw_branch(x, y, heading, branch_length, pen_size):
    painter.penup()
    painter.goto(x, y)
    painter.setheading(heading)
    painter.pensize(pen_size)
    painter.pencolor(24, 16, 34)
    painter.pendown()
    painter.forward(branch_length)

    painter.pensize(max(1, pen_size - 2))
    painter.left(24)
    painter.forward(branch_length * 0.38)
    painter.backward(branch_length * 0.38)
    painter.right(48)
    painter.forward(branch_length * 0.34)
    painter.backward(branch_length * 0.34)


def draw_blossom(x, y, size):
    painter.penup()
    painter.goto(x, y)
    painter.pensize(1)

    for petal_num in range(5):
        painter.goto(x, y)
        painter.setheading(petal_num * 72)
        painter.forward(size)

        painter.pencolor(170, 145, 210)
        painter.fillcolor(170, 145, 210)
        painter.begin_fill()
        painter.circle(size * 0.55)
        painter.end_fill()

    painter.goto(x, y)
    painter.pencolor(228, 214, 150)
    painter.dot(int(size * 0.8))




def draw_side_blossoms():
    # left branches
    draw_branch(-450, 330, -20, 150, 9)
    draw_branch(-450, 250, 8, 100, 7)
    draw_branch(-430, 120, 62, 90, 6)

    # right branches
    draw_branch(450, 325, 200, 145, 9)
    draw_branch(450, 210, 170, 105, 7)
    draw_branch(430, 60, 145, 85, 6)

    # left blossoms
    draw_blossom(-410, 308, 18)
    draw_blossom(-385, 288, 15)
    draw_blossom(-362, 256, 16)
    draw_blossom(-420, 220, 15)
    draw_blossom(-390, 195, 13)
    draw_blossom(-425, 95, 14)
    draw_blossom(-392, 70, 12)

    # right blossoms
    draw_blossom(405, 304, 19)
    draw_blossom(382, 274, 16)
    draw_blossom(355, 246, 15)
    draw_blossom(420, 218, 14)
    draw_blossom(390, 193, 12)
    draw_blossom(430, 72, 13)
    draw_blossom(402, 48, 11)

    # extra small clusters
    draw_blossom(-345, 315, 10)
    draw_blossom(-438, 155, 10)
    draw_blossom(338, 316, 10)
    draw_blossom(444, 140, 10)


def draw_falling_petals():
    for petal_num in range(8):
        x = random.randint(-420, 420)
        y = random.randint(-20, 320)
        size = random.randint(4, 6)
        
        painter.penup()
        painter.goto(x, y)
        painter.pencolor(176, 150, 216)
        painter.fillcolor(176, 150, 216)
        painter.begin_fill()
        painter.circle(size)
        painter.end_fill()


def draw_common_landscape():
    draw_ground()
    draw_left_mountain()
    draw_left_snow()
    draw_lake()
    draw_rocks()
    draw_right_mountain()
    draw_right_snow()


def draw_common_landscape_night():
    draw_ground()
    draw_left_mountain_night()
    draw_left_snow_night()
    draw_lake()
    draw_rocks()
    draw_right_mountain_night()
    draw_right_snow_night()


def sunset_scene():
    t.clear()
    painter.clear()

    draw_sunset_gradient()
    draw_sun()
    draw_clouds()
    draw_common_landscape()

    draw_bird(-200, 220)
    draw_bird(-170, 210)
    draw_bird(-140, 225)
    draw_bird(-110, 215)
    draw_bird(120, 240)
    draw_bird(150, 230)

    trtl.update()

def night_scene():
    t.clear()
    painter.clear()

    draw_night_gradient()
    draw_stars()
    draw_fireworks()
    draw_moon()
    draw_pagoda_building()
    draw_falling_petals()
    draw_common_landscape_night()
    draw_side_blossoms()


    trtl.update()

def change_scene(x, y):
    global scene_state


    if scene_state == 0:
        night_scene()
        scene_state = 1
    else:
        sunset_scene()
        scene_state = 0

sunset_scene()


drawing_window.onclick(change_scene)

wn = trtl.Screen()
wn.mainloop()