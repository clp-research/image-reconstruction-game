import random
from PIL import Image, ImageDraw
import math
import os
from tqdm import tqdm

def random_color():
    return (random.randint(0,255), random.randint(0,255), random.randint(0,255))

def rotate_point(x, y, cx, cy, angle_deg):
    angle_rad = math.radians(angle_deg)
    x_new = cx + (x - cx) * math.cos(angle_rad) - (y - cy) * math.sin(angle_rad)
    y_new = cy + (x - cx) * math.sin(angle_rad) + (y - cy) * math.cos(angle_rad)
    return (x_new, y_new)

def generate_simple_shape(level):
    img = Image.new("RGB", (W, H), random_color())
    draw = ImageDraw.Draw(img)
    shapes = ['rectangle','ellipse','triangle','pieslice']

    min_size = 0.12 * min(W, H)
    max_size = 0.28 * min(W, H)

    if level == 'easy':
        n_figures = random.randint(1, 3)
        placed_shapes = []

        attempts = 0
        while len(placed_shapes) < n_figures and attempts < 500:
            size = random.uniform(min_size, max_size)
            cx = random.uniform(size, W-size)
            cy = random.uniform(size, H-size)
            new_shape = (cx, cy, size, random.choice(shapes))

            # controllo sovrapposizione con bounding circle
            overlap = False
            for sx, sy, ssize, _ in placed_shapes:
                if math.dist((cx, cy), (sx, sy)) < (size + ssize):
                    overlap = True
                    break
            if not overlap:
                placed_shapes.append(new_shape)
            attempts += 1

    else:  # hard
        n_figures = random.randint(1, 5)
        placed_shapes = []

        # prima figura
        size = random.uniform(min_size, max_size)
        cx = random.uniform(size, W-size)
        cy = random.uniform(size, H-size)
        shape1 = (cx, cy, size, random.choice(shapes))
        placed_shapes.append(shape1)

        if n_figures > 1:
            # seconda figura da sovrapporre esattamente al centro della prima
            size2 = random.uniform(min_size, max_size)
            # più grande sotto
            if size2 > size:
                placed_shapes[0], shape1 = (cx, cy, size2, random.choice(shapes)), (cx, cy, size, random.choice(shapes))
            shape2 = (cx, cy, size2, random.choice(shapes))
            placed_shapes.append(shape2)

            # figure aggiuntive senza sovrapposizione
            attempts = 0
            while len(placed_shapes) < n_figures and attempts < 500:
                size_i = random.uniform(min_size, max_size)
                cx_i = random.uniform(size_i, W-size_i)
                cy_i = random.uniform(size_i, H-size_i)
                overlap = False
                for sx, sy, ssize, _ in placed_shapes:
                    if (cx_i != cx or cy_i != cy) and math.dist((cx_i, cy_i), (sx, sy)) < (size_i + ssize):
                        overlap = True
                        break
                if not overlap:
                    placed_shapes.append((cx_i, cy_i, size_i, random.choice(shapes)))
                attempts += 1

    # Disegno
    for cx, cy, size, shape in placed_shapes:
        color = random_color()
        angle = random.uniform(0, 360) if level == 'hard' else 0

        if shape == 'rectangle':
            points = [
                (cx-size, cy-size),
                (cx+size, cy-size),
                (cx+size, cy+size),
                (cx-size, cy+size)
            ]
            if angle != 0:
                points = [rotate_point(x, y, cx, cy, angle) for x, y in points]
            draw.polygon(points, outline=color, fill=color)

        elif shape == 'ellipse':
            bbox = [cx-size, cy-size, cx+size, cy+size]
            draw.ellipse(bbox, outline=color, fill=color)

        elif shape == 'triangle':
            points = [
                (cx, cy-size),
                (cx-size, cy+size),
                (cx+size, cy+size)
            ]
            if angle != 0:
                points = [rotate_point(x, y, cx, cy, angle) for x, y in points]
            draw.polygon(points, outline=color, fill=color)

        elif shape == 'pieslice':
            bbox = [cx-size, cy-size, cx+size, cy+size]
            start_angle = random.uniform(0, 270)
            end_angle = start_angle + random.uniform(40, 140)
            if angle != 0:
                start_angle += angle
                end_angle += angle
            draw.pieslice(bbox, start=start_angle, end=end_angle,
                          outline=color, fill=color)

    return img

# Parametri
W = 1000
H = 1000
path_base = 'new_res/'

# EASY
level = 'easy'
path_easy = path_base + level + '/'
os.makedirs(path_easy, exist_ok=True)
for i in tqdm(range(100)):
    img = generate_simple_shape(level)
    img.save(path_easy + str(i) + '.jpeg')

# HARD
level = 'hard'
path_hard = path_base + level + '/'
os.makedirs(path_hard, exist_ok=True)
for i in tqdm(range(100)):
    img = generate_simple_shape(level)
    img.save(path_hard + str(i) + '.jpeg')
