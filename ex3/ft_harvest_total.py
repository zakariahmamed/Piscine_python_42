def ft_harvest_total() -> None:
    sum = 0
    i = 0
    while i < 3:
        n = int(input(f"Day {i + 1} harvest: "))
        sum += n
        i += 1
    print(f"Total harvest: {sum}")
