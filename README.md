# String Search Algorithms Comparison

This project compares three string search algorithms: Boyer-Moore, Knuth-Morris-Pratt (KMP), and Rabin-Karp.

## Features

- Fetches text content from web sources
- Finds common patterns between texts
- Measures algorithm performance using timeit
- Displays results in tabular format

## Files

- `main.py` - Main script with performance testing
- `text_scrapper.py` - Web content fetching
- `text_reader.py` - Text processing and pattern finding
- `search_algorithms/` - Algorithm implementations

## Usage

```bash
python3 main.py
```

## Algorithm Complexity

### Boyer-Moore
- Time Complexity: O(n/m) average case, O(n*m) worst case
- Space Complexity: O(k) where k is alphabet size
- Best for: Large texts with good character distribution

### Knuth-Morris-Pratt (KMP)
- Time Complexity: O(n + m) where n is text length, m is pattern length
- Space Complexity: O(m) for failure function
- Best for: Repetitive patterns, worst-case scenarios

### Rabin-Karp
- Time Complexity: O(n + m) average case, O(n*m) worst case
- Space Complexity: O(1)
- Best for: Multiple pattern matching, rolling hash applications

## Results

Boyer-Moore typically performs fastest, followed by KMP, with Rabin-Karp being slowest. Performance varies based on text size and pattern characteristics.
