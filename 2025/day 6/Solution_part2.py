import sys

def solve_cephalopod_math():
    filename = 'input.txt'
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = [line.replace('\n', '') for line in f.readlines()]
    except FileNotFoundError:
        print(f"FEHLER: Die Datei '{filename}' Existiert nicht")
        return
    max_len = max(len(line) for line in lines)
    grid = [line.ljust(max_len) for line in lines]
    height = len(grid)

    non_empty_cols = []
    for x in range(max_len):
        is_empty = True
        for y in range(height):
            if grid[y][x] != ' ':
                is_empty = False
                break
        if not is_empty:
            non_empty_cols.append(x)

    if not non_empty_cols:
        print("Keine Daten gefunden.")
        return

    problems = []
    if non_empty_cols:
        current_start = non_empty_cols[0]
        previous_col = non_empty_cols[0]
        
        for col in non_empty_cols[1:]:
            if col > previous_col + 1:
                problems.append((current_start, previous_col + 1))
                current_start = col
            previous_col = col
        problems.append((current_start, previous_col + 1))

    grand_total = 0
    problem_count = 0

    for start_col, end_col in problems:
        numbers = []
        operator = None
        
        for y in range(height):
            line_slice = grid[y][start_col:end_col]
            if '+' in line_slice:
                operator = '+'
                break
            elif '*' in line_slice:
                operator = '*'
                break
        
        if not operator:
            continue

        for x in range(end_col - 1, start_col - 1, -1):
            digits = []
            for y in range(height):
                char = grid[y][x]
                if char.isdigit():
                    digits.append(char)
            
            if digits:
                number_str = "".join(digits)
                numbers.append(int(number_str))

        if numbers:
            problem_count += 1
            if operator == '+':
                result = sum(numbers)
            elif operator == '*':
                result = 1
                for n in numbers:
                    result *= n
            
            grand_total += result

    print("=" * 40)
    print(f"Grand Total: {grand_total}")
    print("=" * 40)
    
    input("Drück Enter")

if __name__ == "__main__":
    solve_cephalopod_math()