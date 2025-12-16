import os

def solve_puzzle_part2():
    filename = 'input.txt'
    TARGET_LENGTH = 12
    total_joltage = 0

    if not os.path.exists(filename):
        print(f"Fehler: Die Datei '{filename}' gibt es nicht")
        return

    try:
        with open(filename, 'r') as f:
            lines = f.readlines()

        for line in lines:
            line = line.strip()
            if not line:
                continue
            n = len(line)
            if n < TARGET_LENGTH:
                print(f"Warnung: Bank '{line}' ist zu kurz für {TARGET_LENGTH} Batterien.")
                continue

            drop_count = n - TARGET_LENGTH
            stack = []

            for digit in line:
              
                while drop_count > 0 and stack and stack[-1] < digit:
                    stack.pop()
                    drop_count -= 1
                stack.append(digit)

          
            best_sequence = "".join(stack[:TARGET_LENGTH])
            total_joltage += int(best_sequence)

        print("-" * 30)
        print(f"Die neue gesamte Output-Joltage beträgt: {total_joltage}")
        print("-" * 30)

    except Exception as e:
        print(f"Error {e}")

if __name__ == "__main__":
    solve_puzzle_part2()
    input("\nDrück Enter")