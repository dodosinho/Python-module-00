def ft_plant_age() -> None:
    number = int(input("Enter plant age in days: "))
    if number > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plants needs more time to grow.")


ft_plant_age()
