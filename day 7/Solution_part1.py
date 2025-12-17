import sys
def solve_teleporter_puzzle():
    filename = 'input.txt'
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            grid = [line.strip() for line in f.readlines() if line.strip()]
    except FileNotFoundError:
        print(f"FEHLER: Die Datei '{filename}' existiert nicht")
        input("Drück Enter")
        return
    if not grid:
        print("Die Datei ist leer")
        return
    H = len(grid)
    W = len(grid[0])  
    start_r, start_c = -1, -1
    for r in range(H):
        for c in range(W):
            if grid[r][c] == 'S':
                start_r, start_c = r, c
                break
        if start_r != -1:
            break
    split_count = 0
    active_beams = set()
    if start_r + 1 < H:
        active_beams.add((start_r + 1, start_c))
    while active_beams:
        next_beams = set()     
        for r, c in active_beams:
            if c < 0 or c >= W or r >= H:
                continue
            cell = grid[r][c]           
            if cell == '.':
                next_r = r + 1
                if next_r < H:
                    next_beams.add((next_r, c))                   
            elif cell == '^':
                split_count += 1              
                next_r = r + 1               
                next_c_left = c - 1
                if next_c_left >= 0 and next_r < H:
                    next_beams.add((next_r, next_c_left))
                next_c_right = c + 1
                if next_c_right < W and next_r < H:
                    next_beams.add((next_r, next_c_right))           
        active_beams = next_beams
    print("-" * 60)
    print(f"Die Tachyonenstrahlen wurden insgesamt {split_count} Mal gespalten.")
    print("=" * 60)
    input("Drück Enter")
if __name__ == "__main__":
    solve_teleporter_puzzle()