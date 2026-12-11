def ft_count_harvest_recursive(
    number: int | None = None, day: int = 1
) -> None:
    if number is None:
        number = int(input("Days until harvest: "))
    if day <= number:
        print(f"Day {day}")
