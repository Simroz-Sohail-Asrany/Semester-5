"""CS302 Part 4: standard-library Tkinter UI. Run: python part4_gui.py"""
import math
import os
import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import part2_algorithms as alg

BG = '#0b1220'
PANEL = '#131f32'
PANEL2 = '#18263d'
TEXT = '#e7eefc'
MUTED = '#99a9c4'
ACCENT = '#3ed5bd'
ORANGE = '#ffbd69'
BLUE = '#6a9dff'
FONT = 'Segoe UI'
BASE = os.path.dirname(os.path.abspath(__file__))


def abbreviated(n, max_chars=48):
    s = str(n)
    if len(s) <= max_chars:
        return s
    return s[:max_chars // 2] + ' ... ' + s[-max_chars // 2:] + f' ({len(s)} digits)'


def read_points(filename):
    with open(filename, encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    if not lines:
        raise ValueError('File is empty.')
    n = int(lines[0])
    if n < 2:
        raise ValueError('Closest Pair needs at least two points.')
    if len(lines) != n + 1:
        raise ValueError(f'Expected {n} point lines after the first line, found {len(lines) - 1}.')
    pts = []
    for lineno, line in enumerate(lines[1:], start=2):
        parts = line.split()
        if len(parts) != 2:
            raise ValueError(f'Line {lineno}: expected two coordinates separated by a space.')
        pts.append(tuple(map(float, parts)))
    return pts


def read_numbers(filename):
    with open(filename, encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
    if len(lines) != 2:
        raise ValueError('Integer multiplication file must contain exactly two integer lines.')
    if not all(s.isdigit() for s in lines):
        raise ValueError('Use two nonnegative integers, one per line.')
    return int(lines[0]), int(lines[1])


def closest_steps(points, limit=65):
    """Explanation of the recursive splits; actual answers come from alg.closest_pair."""
    pts = sorted(points)
    result = []

    def walk(data, level):
        if len(result) >= limit:
            return
        if len(data) <= 3:
            result.append(f'{"  " * level}Base case: {len(data)} point(s), compare all pairs')
            return
        mid = len(data) // 2
        result.append(f'{"  " * level}Split {len(data)} points at x = {data[mid][0]:g} into {mid} + {len(data) - mid}')
        walk(data[:mid], level + 1)
        walk(data[mid:], level + 1)
        if len(result) < limit:
            result.append(f'{"  " * level}Combine: examine candidate pairs near the dividing line')

    walk(pts, 0)
    if len(result) >= limit:
        result.append('... visualization shortened for a large dataset ...')
    return result


def karatsuba_steps(x, y, max_depth=2):
    """Explain only upper recursion levels; avoid huge full recursion-tree output."""
    result = []

    def walk(a, b, depth, label):
        if a < 10 or b < 10:
            result.append(f'{"  " * depth}{label}: base multiplication {abbreviated(a, 22)} x {abbreviated(b, 22)}')
            return
        n = max(len(str(a)), len(str(b)))
        m = n // 2
        p = 10 ** m
        high_a, low_a = divmod(a, p)
        high_b, low_b = divmod(b, p)
        result.append(f'{"  " * depth}{label}: split at 10^{m}; x=(a*10^{m})+b, y=(c*10^{m})+d')
        result.append(f'{"  " * depth}  a={abbreviated(high_a, 28)}, b={abbreviated(low_a, 28)}')
        result.append(f'{"  " * depth}  c={abbreviated(high_b, 28)}, d={abbreviated(low_b, 28)}')
        result.append(f'{"  " * depth}  Compute z2=a*c, z0=b*d, z1=(a+b)(c+d)-z2-z0')
        if depth < max_depth:
            walk(high_a, high_b, depth + 1, 'z2 branch')
            walk(low_a, low_b, depth + 1, 'z0 branch')
            walk(high_a + low_a, high_b + low_b, depth + 1, 'middle branch')
        else:
            result.append(f'{"  " * depth}  ... deeper recursion omitted from display ...')
        result.append(f'{"  " * depth}Recombine: z2*10^{2*m} + z1*10^{m} + z0')

    walk(x, y, 0, 'Root')
    return result


class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Divide & Conquer  |  CS302 Visual Lab')
        self.geometry('1160x760')
        self.minsize(850, 620)
        self.configure(bg=BG)
        self.filepath = None
        self.data = None
        self.result = None
        self.running = False
        self.selected = tk.StringVar(value='closest')
        self.file_text = tk.StringVar(value='No input file selected')
        self.status_text = tk.StringVar(value='Select an algorithm and choose a dataset to begin.')
        self.create_layout()

    def label(self, parent, text, size=11, color=TEXT, weight='normal', **kw):
        return tk.Label(parent, text=text, bg=parent.cget('bg'), fg=color,
                        font=(FONT, size, weight), **kw)

    def create_layout(self):
        header = tk.Frame(self, bg=BG)
        header.pack(fill='x', padx=26, pady=(20, 12))
        self.label(header, 'DIVIDE & CONQUER', 11, ACCENT, 'bold').pack(anchor='w')
        self.label(header, 'Algorithm Visual Lab', 24, TEXT, 'bold').pack(anchor='w', pady=(3, 0))
        self.label(header, 'CS302  /  Part 4  /  Interactive algorithm demonstration', 10, MUTED).pack(anchor='w', pady=(3, 0))

        top = tk.Frame(self, bg=PANEL, padx=19, pady=17)
        top.pack(fill='x', padx=26)
        self.label(top, '01   CHOOSE ALGORITHM', 10, MUTED, 'bold').pack(anchor='w')
        buttons = tk.Frame(top, bg=PANEL)
        buttons.pack(fill='x', pady=(10, 14))
        for text, value in [('Closest Pair of Points', 'closest'), ('Karatsuba Integer Multiplication', 'mult')]:
            tk.Radiobutton(buttons, text=text, value=value, variable=self.selected,
                           command=self.change_algorithm, bg=PANEL, fg=TEXT, selectcolor=PANEL2,
                           activebackground=PANEL, activeforeground=ACCENT, font=(FONT, 11),
                           highlightthickness=0).pack(side='left', padx=(0, 30))
        file_row = tk.Frame(top, bg=PANEL)
        file_row.pack(fill='x')
        tk.Button(file_row, text='  Browse .txt file  ', command=self.browse,
                  bg=BLUE, fg='#071324', relief='flat', font=(FONT, 11, 'bold'),
                  padx=14, pady=9, cursor='hand2').pack(side='left')
        tk.Label(file_row, textvariable=self.file_text, bg=PANEL, fg=MUTED,
                 font=(FONT, 10), anchor='w').pack(side='left', fill='x', expand=True, padx=14)
        self.run_button = tk.Button(file_row, text='  RUN ALGORITHM  ', command=self.run_algorithm,
                                    bg=ACCENT, fg='#081c1d', relief='flat', font=(FONT, 11, 'bold'),
                                    padx=12, pady=9, cursor='hand2')
        self.run_button.pack(side='right')

        status = tk.Label(self, textvariable=self.status_text, anchor='w', bg=BG,
                          fg=MUTED, font=(FONT, 10))
        status.pack(fill='x', padx=28, pady=(11, 8))

        paned = tk.PanedWindow(self, orient='horizontal', sashwidth=8,
                               bg=BG, bd=0, relief='flat')
        paned.pack(fill='both', expand=True, padx=26, pady=(0, 22))
        left = tk.Frame(paned, bg=PANEL)
        right = tk.Frame(paned, bg=PANEL)
        paned.add(left, minsize=360, width=630)
        paned.add(right, minsize=300)
        self.label(left, '02   VISUALIZATION', 10, MUTED, 'bold').pack(anchor='w', padx=18, pady=(15, 8))
        self.canvas = tk.Canvas(left, bg='#0e192b', highlightthickness=0, height=300)
        self.canvas.pack(fill='both', expand=True, padx=15, pady=(0, 12))
        self.canvas.bind('<Configure>', lambda _: self.draw())
        self.label(left, '03   RECURSION / ALGORITHM STEPS', 10, MUTED, 'bold').pack(anchor='w', padx=18, pady=(2, 7))
        steps_frame = tk.Frame(left, bg=PANEL)
        steps_frame.pack(fill='both', padx=15, pady=(0, 15))
        self.steps = tk.Text(steps_frame, height=9, bg='#0e192b', fg=TEXT, bd=0,
                             insertbackground=TEXT, font=('Consolas', 10),
                             wrap='word', padx=12, pady=12)
        step_scroll = tk.Scrollbar(steps_frame, command=self.steps.yview)
        self.steps.configure(yscrollcommand=step_scroll.set)
        step_scroll.pack(side='right', fill='y')
        self.steps.pack(side='left', fill='both', expand=True)
        self.steps.configure(state='disabled')
        self.label(right, '04   RESULTS & METRICS', 10, MUTED, 'bold').pack(anchor='w', padx=18, pady=(15, 10))
        self.results = tk.Text(right, bg=PANEL, fg=TEXT, bd=0, padx=18, pady=5,
                               wrap='word', font=(FONT, 11), spacing3=9)
        self.results.pack(fill='both', expand=True)
        self.results.tag_configure('title', font=(FONT, 15, 'bold'), foreground=ACCENT)
        self.results.tag_configure('small', foreground=MUTED, font=(FONT, 10))
        self.results.tag_configure('value', foreground=ORANGE, font=(FONT, 11, 'bold'))
        self.results.configure(state='disabled')
        self.set_results([('Ready to explore', 'title'), ('\nSelect a .txt input file and click RUN ALGORITHM.\n', None),
                          ('The application uses your original Part 2 algorithm functions.', 'small')])
        self.set_steps(['Recursive steps will appear here after you run an algorithm.'])

    def change_algorithm(self):
        self.filepath = None
        self.data = None
        self.result = None
        self.file_text.set('No input file selected')
        self.status_text.set('Select a matching input dataset for the chosen algorithm.')
        self.set_steps(['Choose a matching .txt file, then click RUN ALGORITHM.'])
        self.set_results([('Ready to explore', 'title')])
        self.draw()

    def browse(self):
        default_dir = os.path.join(BASE, 'datasets')
        selected = filedialog.askopenfilename(title='Choose algorithm input file',
                        initialdir=default_dir if os.path.isdir(default_dir) else BASE,
                        filetypes=[('Text datasets', '*.txt'), ('All files', '*.*')])
        if not selected:
            return
        try:
            data = read_points(selected) if self.selected.get() == 'closest' else read_numbers(selected)
        except (OSError, ValueError, OverflowError) as exc:
            messagebox.showerror('Invalid dataset', str(exc))
            return
        self.filepath = selected
        self.data = data
        self.result = None
        self.file_text.set(os.path.basename(selected))
        self.status_text.set('File loaded successfully. Click RUN ALGORITHM.')
        self.draw()
        self.set_steps(['File loaded. Press RUN ALGORITHM to calculate and show the steps.'])
        if self.selected.get() == 'closest':
            self.set_results([('Input ready', 'title'), (f'\nLoaded points: {len(data):,}\n', None)])
        else:
            self.set_results([('Input ready', 'title'),
                              (f'\nNumber A digits: {len(str(data[0])):,}\nNumber B digits: {len(str(data[1])):,}\n', None)])

    def run_algorithm(self):
        if self.running:
            return
        if self.data is None:
            messagebox.showinfo('Choose a file', 'Please select a valid .txt dataset first.')
            return
        self.running = True
        self.run_button.configure(state='disabled', text='RUNNING...')
        self.status_text.set('Running your original divide-and-conquer implementation...')
        mode, data = self.selected.get(), self.data

        def worker():
            try:
                start = time.perf_counter()
                if mode == 'closest':
                    d, pair = alg.closest_pair(data)
                    elapsed = (time.perf_counter() - start) * 1000
                    result = {'distance': d, 'pair': pair, 'checks': alg.dist_count,
                              'elapsed': elapsed, 'steps': closest_steps(data)}
                else:
                    x, y = data
                    alg.base_count = alg.call_count = 0
                    product = alg.karatsuba(x, y)
                    elapsed = (time.perf_counter() - start) * 1000
                    result = {'product': product, 'calls': alg.call_count,
                              'bases': alg.base_count, 'elapsed': elapsed,
                              'steps': karatsuba_steps(x, y)}
                self.after(0, lambda: self.finished(result, None))
            except Exception as exc:
                error = str(exc)
                self.after(0, lambda: self.finished(None, error))

        threading.Thread(target=worker, daemon=True).start()

    def finished(self, result, error):
        self.running = False
        self.run_button.configure(state='normal', text='  RUN ALGORITHM  ')
        if error:
            self.status_text.set('Algorithm failed. Review the input file.')
            messagebox.showerror('Execution error', error)
            return
        self.result = result
        self.status_text.set(f'Completed successfully in {result["elapsed"]:.3f} ms.')
        self.set_steps(result['steps'])
        if self.selected.get() == 'closest':
            p, q = result['pair']
            items = [('Closest Pair of Points', 'title'),
                     ('\nClosest points\n', 'small'), (f'{p}\n{q}\n', 'value'),
                     ('\nMinimum distance\n', 'small'), (f'{result["distance"]:.8f}\n', 'value'),
                     ('\nPoints processed\n', 'small'), (f'{len(self.data):,}\n', 'value'),
                     ('\nD&C distance calculations\n', 'small'), (f'{result["checks"]:,}\n', 'value'),
                     ('\nBrute-force pair count (theoretical)\n', 'small'),
                     (f'{len(self.data) * (len(self.data) - 1) // 2:,}\n', 'value'),
                     ('\nExecution time\n', 'small'), (f'{result["elapsed"]:.3f} ms\n', 'value')]
        else:
            x, y = self.data
            items = [('Karatsuba Multiplication', 'title'),
                     ('\nNumber A\n', 'small'), (abbreviated(x, 75) + '\n', 'value'),
                     ('\nNumber B\n', 'small'), (abbreviated(y, 75) + '\n', 'value'),
                     ('\nProduct\n', 'small'), (abbreviated(result['product'], 100) + '\n', 'value'),
                     ('\nProduct digits\n', 'small'), (f'{len(str(result["product"])):,}\n', 'value'),
                     ('\nRecursive calls\n', 'small'), (f'{result["calls"]:,}\n', 'value'),
                     ('\nBase multiplications\n', 'small'), (f'{result["bases"]:,}\n', 'value'),
                     ('\nSchoolbook digit products (estimate)\n', 'small'),
                     (f'{len(str(x)) * len(str(y)):,}\n', 'value'),
                     ('\nExecution time\n', 'small'), (f'{result["elapsed"]:.3f} ms\n', 'value')]
        self.set_results(items)
        self.draw()

    def set_steps(self, lines):
        self.steps.configure(state='normal')
        self.steps.delete('1.0', 'end')
        self.steps.insert('end', '\n'.join(lines))
        self.steps.configure(state='disabled')

    def set_results(self, items):
        self.results.configure(state='normal')
        self.results.delete('1.0', 'end')
        for text, tag in items:
            self.results.insert('end', text, tag if tag else ())
        self.results.configure(state='disabled')

    def draw(self):
        if not hasattr(self, 'canvas'):
            return
        c = self.canvas
        c.delete('all')
        w, h = max(c.winfo_width(), 100), max(c.winfo_height(), 100)
        if self.selected.get() == 'closest' and self.data is not None:
            points = self.data
            pad = 35
            xs, ys = [p[0] for p in points], [p[1] for p in points]
            xmin, xmax = min(xs), max(xs)
            ymin, ymax = min(ys), max(ys)
            dx, dy = xmax - xmin or 1, ymax - ymin or 1

            def pos(p):
                return (pad + (p[0] - xmin) / dx * (w - 2 * pad),
                        h - pad - (p[1] - ymin) / dy * (h - 2 * pad))

            for k in range(1, 5):
                xx = pad + k / 5 * (w - pad * 2)
                yy = pad + k / 5 * (h - pad * 2)
                c.create_line(xx, pad, xx, h - pad, fill='#24324a', dash=(2, 6))
                c.create_line(pad, yy, w - pad, yy, fill='#24324a', dash=(2, 6))
            for p in points:
                x, y = pos(p)
                c.create_oval(x - 2.1, y - 2.1, x + 2.1, y + 2.1, fill=BLUE, outline='')
            if self.result:
                p, q = self.result['pair']
                x1, y1 = pos(p)
                x2, y2 = pos(q)
                c.create_line(x1, y1, x2, y2, fill=ORANGE, width=3)
                for x, y in [(x1, y1), (x2, y2)]:
                    c.create_oval(x - 6, y - 6, x + 6, y + 6, fill=ORANGE, outline='#fff1cd', width=1)
                c.create_text(w // 2, 18, text='Closest pair highlighted in orange', fill=ORANGE,
                              font=(FONT, 10, 'bold'))
            else:
                c.create_text(w // 2, 18, text=f'{len(points):,} input points', fill=MUTED, font=(FONT, 10))
        elif self.selected.get() == 'mult':
            c.create_text(w // 2, 40, text='KARATSUBA  /  THREE SUBPROBLEMS',
                          fill=ACCENT, font=(FONT, 12, 'bold'))
            boxes = [(0.5, 0.25, 'x × y'), (0.2, 0.58, 'z₂ = a × c'),
                     (0.5, 0.58, 'z₀ = b × d'), (0.8, 0.58, 'z₁ = (a+b)(c+d) − z₂ − z₀')]
            for i in (1, 2, 3):
                c.create_line(w * 0.5, h * 0.3, w * boxes[i][0], h * 0.51, fill=BLUE, width=2)
            for x, y, title in boxes:
                bx, by = w * x, h * y
                bw = min(180, max(105, w * 0.24))
                c.create_rectangle(bx - bw / 2, by - 25, bx + bw / 2, by + 25,
                                   fill=PANEL2, outline=BLUE, width=2)
                c.create_text(bx, by, text=title, fill=TEXT, font=(FONT, 9, 'bold'), width=bw - 8)
            c.create_text(w * 0.5, h * 0.85, text='result = z₂×10²ᵐ + z₁×10ᵐ + z₀',
                          fill=ORANGE, font=(FONT, 12, 'bold'))
        else:
            c.create_text(w // 2, h // 2 - 13, text='Your data visualization will appear here',
                          fill=TEXT, font=(FONT, 13, 'bold'))
            c.create_text(w // 2, h // 2 + 17, text='Choose a text file to load the dataset',
                          fill=MUTED, font=(FONT, 10))


if __name__ == '__main__':
    Application().mainloop()
