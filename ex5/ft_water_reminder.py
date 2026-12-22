def ft_water_reminder() -> None:
    l_watering = int(input("Days since last watering: "))
    if l_watering > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
