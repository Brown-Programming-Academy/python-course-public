def div_list(my_tuple, index):
    try:
        print(f"my_tuple.count(20) = {my_tuple.count(20)}")
        print(100 / my_tuple[index])
    except ZeroDivisionError as e:
        print(f"ZeroDivisionError - {e}")
    except TypeError as e:
        print(f"TypeError - {e}")
    except IndexError as e:
        print(f"IndexError - {e}")
    except AttributeError as e:
        print(f"AttributeError - {e}")

# main
div_list(10, 8)

my_tuple = (20, 10, 0, "banana", None)

for i in range(len(my_tuple) + 1):
    div_list(my_tuple, i)