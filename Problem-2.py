def first_a_odd_numbers(a: int) -> list[int]:
    count = max(0, int(a))
    return [2 * i + 1 for i in range(count)]


if __name__ == "__main__":
    try:
        a_input = int(input("Enter a (integer): "))
        series = first_a_odd_numbers(a_input)
        print(", ".join(str(n) for n in series))
    except Exception as e:
        print(f"Error: {e}")