import os

def is_invalid_id(number):
    s = str(number)
    length = len(s)
    for k in range(2, length + 1):
        if length % k == 0:
            chunk_size = length // k
            pattern = s[:chunk_size]
            if pattern * k == s:
                return True
                
    return False

def main():
    input_filename = 'input.txt'
    try:
        with open(input_filename, 'r') as f:
            
            content = f.read().replace('\n', '').strip()
    except Exception as e:
        print(f"error: {e}")
        return

    ranges_list = content.split(',')
    
    total_sum = 0
    count_invalid = 0
    
    
    for r in ranges_list:
        if '-' not in r:
            continue
        start_str, end_str = r.split('-')
        start = int(start_str)
        end = int(end_str)

        for num in range(start, end + 1):
            if is_invalid_id(num):
                total_sum += num
                count_invalid += 1

    print("-" * 30)
    print(f"Lösung (Summe aller ungültigen IDs): {total_sum}")
    print("-" * 30)
    
   
    input("Drück Enter")

if __name__ == '__main__':
    main()