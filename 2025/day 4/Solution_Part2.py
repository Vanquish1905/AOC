import sys

def count_neighbors(grid, r, c):
    rows = len(grid)
    cols = len(grid[0])
    count = 0
    
    directions = [
        (-1, -1), (-1, 0), (-1, 1), 
        (0, -1),           (0, 1),  
        (1, -1),  (1, 0),  (1, 1)   
    ]

    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            if grid[nr][nc] == '@':
                count += 1
    return count

def solve_part2(initial_grid):
    grid = [list(row) for row in initial_grid]
    total_removed = 0
    iteration = 0
    
    while True:
        iteration += 1
        removable_coords = []
        rows = len(grid)
        cols = len(grid[0])
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '@':
                    neighbor_count = count_neighbors(grid, r, c)
                    if neighbor_count < 4:
                        removable_coords.append((r, c))

        if not removable_coords:
            break

        num_removed_in_step = len(removable_coords)
        for r, c in removable_coords:
            grid[r][c] = '.' 
            
        total_removed += num_removed_in_step
    return total_removed

def main():
    try:
        with open('input.txt', 'r') as f:
            initial_grid = [line.strip() for line in f if line.strip()]
            
    except FileNotFoundError:
   
        return     print("\nFEHLER: Die Datei 'input.txt' exestiert nicht")
    
    if not initial_grid:
        print("\nFEHLER: Die Datei 'input.txt' ist leer.")
        input("\nDrück Enter")
        return
    if not all(len(row) == len(initial_grid[0]) for row in initial_grid):
        print("\nFEHLER: Reihen sind nicht gleich lang.")
        input("\nDrück Enter")
        return
    
    try:
        final_count = solve_part2(initial_grid)

        print("\n" + "=" * 50)
        print(f"Die Gesamtzahl der entfernten Papierrollen beträgt: {final_count}")
        print("=" * 50)
        
    except Exception as e:
        print(f"\nError {e}")
    input("\nDrück Enter")

if __name__ == "__main__":
    main()