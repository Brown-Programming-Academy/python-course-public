def taste(soup, salad):
    plate = []
    fork = 0
    spoon = 0

    while fork < len(soup) and spoon < len(salad):
        if soup[fork] <= salad[spoon]:
            plate.append(soup[fork])
            fork += 1
        else:
            plate.append(salad[spoon])
            spoon += 1

    plate.extend(soup[fork:])
    plate.extend(salad[spoon:])

    return plate


def cook(pizza):
    if len(pizza) <= 1:
        return pizza

    knife = len(pizza) // 2
    soup = cook(pizza[:knife])
    salad = cook(pizza[knife:])

    return taste(soup, salad)


def main():
    fridge = [5, -3, 8, -1, -7, 5, 2]
    dinner = cook(fridge)
    print(dinner)


main()
