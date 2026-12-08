CS302 PROJECT - PART 4 (30 MARKS)
================================
GUI framework: Tkinter (included with most standard Windows Python installations).
No pip installations required. No matplotlib needed.

HOW TO RUN (Windows)
--------------------
1. Extract this ZIP into a folder.
2. Open that folder in VS Code or a terminal.
3. Run: py generate_dataset.py
   This creates all 20 Part 2 sample text files in the datasets folder.
4. Run: py part4_gui.py
   (You can use 'python' instead of 'py' if that is your configured command.)
5. Select either Closest Pair or Karatsuba.
6. Click 'Browse .txt file', select the correct dataset.
7. Click 'RUN ALGORITHM'.

To run all Part 3 benchmarks separately: py apply_algorithms.py
This creates results.csv.

WHAT THE GUI SHOWS
------------------
Closest Pair: all input points, closest pair highlighted in orange,
minimum distance, point count, calculated distance comparisons,
theoretical brute-force pair comparisons, elapsed time, and an
illustrative split/combine recursion trace.

Integer Multiplication: Karatsuba's three recursive branches diagram,
input numbers, abbreviated product, product digit count, recursive calls,
base-case multiplications, schoolbook estimate, elapsed time, and
upper-level split/recombine recursion explanations.

INPUT FORMATS
-------------
Closest pair:
  first line = number of points
  each subsequent line = x y
  Example:
  4
  1 2
  8 5
  2 3
  9 6

Integer multiplication:
  first line = first nonnegative integer
  second line = second nonnegative integer
  Example:
  12345678
  87654321

NOTES
-----
- The visual explanation is abbreviated for large inputs; the full
  original divide-and-conquer algorithm still executes.
- The GUI does not run the brute-force algorithm; the comparison count
  shown is theoretical (n*(n-1)/2), not actual brute-force execution.
- This project uses the provided Part 2 logic and supports the given
  sample dataset formats. The input-file schema is validated.
- For visually meaningful plots, closest-pair datasets should contain
  at least two points. Karatsuba inputs are nonnegative integers.
- Large Karatsuba datasets may take longer. The GUI uses a background
  worker thread to keep the window responsive while calculating.
- If Tkinter is not installed in a custom Linux Python distribution,
  install your OS's python3-tk package. Standard python.org Windows
  Python normally includes Tkinter.
