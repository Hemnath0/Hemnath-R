from typing import Dict, List

def count_divisibility(numbers: List[int]) -> Dict[int, int]:
    result: Dict[int, int] = {i: 0 for i in range(1, 10)}
    for n in numbers:
        for d in range(1, 10):
            if n % d == 0:
                result[d] += 1
    return result

if __name__ == "__main__":
    try:
        print("Enter numbers separated by spaces (e.g., 1 2 8 9 12 46 76 82 15 20 30):")
        user_input = input().strip()
        data = [int(x) for x in user_input.split()]
        result = count_divisibility(data)
        print(result)
    except Exception as e:
        print(f"Error: {e}")
        print("Please enter valid integers separated by spaces.")
