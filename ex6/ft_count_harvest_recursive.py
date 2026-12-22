def ft_count(current_day: int, n: int) -> None:
    if current_day <= n:
        print(f"Day {current_day}")
        ft_count(current_day+1, n)


def ft_count_harvest_recursive() -> None:
    n = int(input("Days until harvest: "))
    current_day = 1
    ft_count(current_day, n)
    print("Harvest time!")
