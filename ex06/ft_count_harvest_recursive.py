def ft_count_harvest_recursive(number=None, day=1):
    if number is None:
        number = int(input("Days until harvest: "))
    if day <= number:
        print(f"Day {day}")
