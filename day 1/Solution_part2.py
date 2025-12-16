import os

def solve_part_2():
    file_name = "input.txt"
    current_pos = 50
    zero_hits = 0
    try:
        with open(file_name, 'r') as f:
            lines = f.readlines()

        for line in lines:
            line = line.strip()
            if not line: 
                continue

            
            direction = line[0].upper()
            try:
                amount = int(line[1:])
            except ValueError:
                continue

          
            for _ in range(amount):
                if direction == 'R':
                  
                    current_pos = (current_pos + 1) % 100
                elif direction == 'L':
                   
                    current_pos = (current_pos - 1) % 100
                
                
                if current_pos == 0:
                    zero_hits += 1

      
        print("\n" + "="*30)
        print(f"LÖSUNG TEIL 2: {zero_hits}")
        print("="*30 + "\n")

    except Exception as e:
        print(f"\n unexpectet error: {e}")

if __name__ == "__main__":
    solve_part_2()
  
    input("Drücke ENTER")