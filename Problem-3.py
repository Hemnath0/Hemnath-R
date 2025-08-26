def odd_series_nearest_lower_odd_count(a: int) -> list[int]:
    if a < 1:
        return []
    n_terms = a if a % 2 == 1 else a - 1
    return [2 * i + 1 for i in range(n_terms)]


if __name__ == "__main__":
    try:
        a_input = int(input("Enter a (integer): "))
        series = odd_series_nearest_lower_odd_count(a_input)
        print(", ".join(str(n) for n in series))
    except Exception as e:
        print(f"Error: {e}")