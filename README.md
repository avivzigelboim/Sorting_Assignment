# Sorting Assignment

**Student name:** Aviv Zigelboim

## Overview

In this project, I implemented three sorting algorithms and compared their running times on random arrays and nearly sorted arrays.

The selected algorithms are:

- Bubble Sort (1)
- Selection Sort (2)
- Quick Sort (5)

## How to Run

Example command:

```bash
python run_experiments.py -a 1 2 5 -s 100 500 3000 -e 1 -r 20
```

Arguments:

- `-a` – Which algorithms to run


  `1` = Bubble Sort  
  `2` = Selection Sort  
  `5` = Quick Sort

- `-s` – array sizes

- `-e` – experiment type / noise level 


  `1` = nearly sorted array with 5% noise  
  `2` = nearly sorted array with 20% noise

- `-r` – number of repetitions for each measurement

## Result 1 – Random Arrays

![Random Arrays](result1.png)

The graph compares the running times of the three algorithms on random arrays of different sizes.

Bubble Sort and Selection Sort become much slower as the array size increases, which matches their time complexity of O(n²).

Quick Sort is much faster, especially for larger arrays, because its average running time is O(n log n).

## Result 2 – Nearly Sorted Arrays with 5% Noise

![Nearly Sorted Arrays](result2.png)

In this experiment, the arrays were sorted first and then slightly shuffled by adding 5% noise.

Bubble Sort became faster because fewer elements had to be swapped.

Selection Sort showed almost no change because it still searches the remaining part of the array for the minimum element in every iteration, even when the array is almost sorted.

Quick Sort remained the fastest algorithm and showed only a small change in running time.

Overall, Bubble Sort benefits more from nearly sorted input, Selection Sort is barely affected, and Quick Sort remains efficient in both experiments.