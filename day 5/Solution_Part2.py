import os
import re

def solve_puzzle_optimized(filename="input.txt"):
    if not os.path.exists(filename):
        return f"Error: File '{filename}' Existiert nicht."

    with open(filename, 'r') as f:
        lines = f.readlines()

    raw_ranges = []
    for line in lines:
        line = line.strip()
        match = re.match(r'^(\d+)-(\d+)$', line)
        if match:
            start, end = int(match.group(1)), int(match.group(2))
            raw_ranges.append((start, end))

    raw_ranges.sort(key=lambda x: x[0])
    merged_ranges = []
    if raw_ranges:
        current_start, current_end = raw_ranges[0]

        for i in range(1, len(raw_ranges)):
            next_start, next_end = raw_ranges[i]

            if next_start <= current_end: 
                current_end = max(current_end, next_end)
            else:
                merged_ranges.append((current_start, current_end))
                current_start, current_end = next_start, next_end

        merged_ranges.append((current_start, current_end))

    total_count = 0
    for start, end in merged_ranges:
        total_count += (end - start + 1)

    return f"Total unique fresh ingredient IDs: **{total_count}**"

def main():
    try:
        result = solve_puzzle_optimized()
        print("\n" + "="*60)
        print(f"Algorithm: Sorted Interval Merge (O(N log N))")
        print("="*60 + "\n")
    except Exception as e:
        print(f"An unexpected error: {e}")
    input("Drück Enter")

if __name__ == "__main__":
    main()