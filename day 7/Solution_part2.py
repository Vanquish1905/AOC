import sys

def solve_quantum_teleporter_puzzle():
    filename = 'input.txt'
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            grid = [line.rstrip() for line in f.readlines()]
    except FileNotFoundError:
        print(f"FEHLER: Die Datei '{filename}' existiert nicht.")
        input("Drücken Enter")
        return
    grid = [line for line in grid if line.strip()]

    if not grid:
        print("Die Datei ist leer")
        return

    H = len(grid)
    W = len(grid[0])
    
    r_start, c_start = -1, -1
    for r in range(H):
        try:
            c_start = grid[r].index('S')
            r_start = r
            break
        except ValueError:
            continue

    current_row_counts = {c_start: 1}
    total_timelines = 0

    for r in range(r_start, H):
        next_row_counts = {}

        for c, count in current_row_counts.items():
            
            if c < 0 or c >= W:
                total_timelines += count
                continue

            if r == H - 1:
                total_timelines += count
                continue
            next_r = r + 1
            cell = grid[next_r][c]

            if cell == '.' or cell == 'S':
                if next_r + 1 < H:
                    next_row_counts[c] = next_row_counts.get(c, 0) + count
                else:
                    total_timelines += count

            elif cell == '^':
                c_left = c - 1
                if c_left >= 0:
                    if next_r + 1 < H:
                        next_row_counts[c_left] = next_row_counts.get(c_left, 0) + count
                    else:
                        total_timelines += count
                else:
                    total_timelines += count
                c_right = c + 1
                if c_right < W:
                    if next_r + 1 < H:
                        next_row_counts[c_right] = next_row_counts.get(c_right, 0) + count
                    else:
                        total_timelines += count
                else:
                    total_timelines += count
        current_row_counts = next_row_counts

        if not current_row_counts:
            break

    print("-" * 60)
    print(f"Die Gesamtzahl der aktiven Zeitlinien beträgt: {total_timelines}")
    print("=" * 60)
    input("Drücken Enter")

if __name__ == "__main__":
    solve_quantum_teleporter_puzzle()