import os
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'datasets')
os.makedirs(DATA_DIR, exist_ok=True)
point_counts = [120, 150, 200, 300, 500, 750, 1000, 2000, 3000, 5000]
coordinate_limits = [1000, 1000, 5000, 5000, 10000, 10000, 50000, 50000, 100000, 100000]
digit_counts = [101, 128, 200, 256, 400, 512, 1000, 1500, 2000, 4000]

for i in range(10):
    random.seed(2026 + i)
    n = point_counts[i]
    limit = coordinate_limits[i]
    points = set()
    while len(points) < n:
        points.add((random.randint(0, limit), random.randint(0, limit)))
    points = list(points)
    random.shuffle(points)
    with open(os.path.join(DATA_DIR, f'closest_pair_{i + 1:02}.txt'), 'w') as f:
        f.write(str(n) + '\n')
        for x, y in points:
            f.write(f'{x} {y}\n')
    numbers = []
    for k in range(2):
        random.seed(3026 + i + 500 * k)
        digits = str(random.randint(1, 9))
        for _ in range(digit_counts[i] - 1):
            digits += str(random.randint(0, 9))
        numbers.append(digits)
    with open(os.path.join(DATA_DIR, f'int_mult_{i + 1:02}.txt'), 'w') as f:
        f.write(numbers[0] + '\n' + numbers[1] + '\n')
print('20 files created in the datasets folder')
