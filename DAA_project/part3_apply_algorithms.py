import csv
import os
import time
import part2_algorithms as alg

BASE = os.path.dirname(os.path.abspath(__file__))

def read_points(filename):
    with open(filename) as f:
        n = int(f.readline())
        return [tuple(map(int, f.readline().split())) for _ in range(n)]

def read_two_numbers(filename):
    with open(filename) as f:
        return int(f.readline()), int(f.readline())

def main():
    closest_rows, mult_rows = [], []
    print('CLOSEST PAIR OF POINTS')
    for i in range(1, 11):
        name = f'closest_pair_{i:02}.txt'
        points = read_points(os.path.join(BASE, 'datasets', name))
        n = len(points)
        start = time.perf_counter()
        d, pair = alg.closest_pair(points)
        dc_time = (time.perf_counter() - start) * 1000
        dc_count = alg.dist_count
        start = time.perf_counter()
        best, _ = alg.brute_force_closest(points)
        bf_time = (time.perf_counter() - start) * 1000
        bf_count = n * (n - 1) // 2
        check = 'OK' if abs(d - best) < 1e-6 else 'WRONG'
        closest_rows.append([name, n, f'{d:.4f}', str(pair), dc_count, bf_count, f'{dc_time:.1f}', f'{bf_time:.1f}', check])
        print(name, '| n =', n, '|', check)
    print('\nINTEGER MULTIPLICATION (Karatsuba)')
    for i in range(1, 11):
        name = f'int_mult_{i:02}.txt'
        a, b = read_two_numbers(os.path.join(BASE, 'datasets', name))
        alg.base_count = alg.call_count = 0
        start = time.perf_counter()
        product = alg.karatsuba(a, b)
        elapsed = (time.perf_counter() - start) * 1000
        check = 'OK' if product == a * b else 'WRONG'
        mult_rows.append([name, len(str(a)), str(product)[:12] + '...', len(str(product)), alg.base_count, alg.call_count, len(str(a)) * len(str(b)), f'{elapsed:.1f}', check])
        print(name, '| digits =', len(str(a)), '|', check)
    with open(os.path.join(BASE, 'results.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['CLOSEST PAIR OF POINTS'])
        w.writerow(['file', 'n', 'min distance', 'closest pair', 'D&C distance calcs', 'brute force calcs', 'D&C ms', 'brute ms', 'check'])
        w.writerows(closest_rows)
        w.writerow([])
        w.writerow(['INTEGER MULTIPLICATION (Karatsuba)'])
        w.writerow(['file', 'digits', 'product (start)', 'product digits', 'base products', 'recursive calls', 'school-book digit products', 'ms', 'check'])
        w.writerows(mult_rows)
    print('\nResults saved in results.csv')

if __name__ == '__main__':
    main()
