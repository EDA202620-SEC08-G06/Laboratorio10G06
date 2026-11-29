def new_list():
    newlist = {
        "size": 0,
        "elements": []
    }
    return newlist


def add_first(my_list, element):
    my_list["elements"].insert(0, element)
    my_list["size"] += 1
    return my_list


def add_last(my_list, element):
    my_list["elements"].append(element)
    my_list["size"] += 1
    return my_list


def is_empty(my_list):
    return my_list["size"] == 0


def size(my_list):
    return my_list["size"]


def first_element(my_list):
    if is_empty(my_list):
        return None
    return my_list["elements"][0]


def last_element(my_list):
    if is_empty(my_list):
        return None
    return my_list["elements"][-1]


def get_element(my_list, pos):
    if pos < 0 or pos >= my_list["size"]:
        return None
    return my_list["elements"][pos]


def remove_first(my_list):
    if is_empty(my_list):
        return None

    element = my_list["elements"].pop(0)
    my_list["size"] -= 1
    return element


def remove_last(my_list):
    if is_empty(my_list):
        return None

    element = my_list["elements"].pop()
    my_list["size"] -= 1
    return element


def insert_element(my_list, element, pos):
    my_list["elements"].insert(pos, element)
    my_list["size"] += 1
    return my_list


def is_present(my_list, element, compare_function):
    for pos in range(my_list["size"]):
        if compare_function(element, my_list["elements"][pos]) == 0:
            return pos
    return -1


def delete_element(my_list, pos):
    if pos < 0 or pos >= my_list["size"]:
        return my_list

    my_list["elements"].pop(pos)
    my_list["size"] -= 1
    return my_list


def change_info(my_list, pos, new_info):
    if pos < 0 or pos >= my_list["size"]:
        return my_list

    my_list["elements"][pos] = new_info
    return my_list


def exchange(my_list, pos_1, pos_2):
    if pos_1 < 0 or pos_1 >= my_list["size"]:
        return my_list

    if pos_2 < 0 or pos_2 >= my_list["size"]:
        return my_list

    temp = my_list["elements"][pos_1]
    my_list["elements"][pos_1] = my_list["elements"][pos_2]
    my_list["elements"][pos_2] = temp

    return my_list


def sub_list(my_list, pos, num_elements):
    new_sublist = new_list()

    for i in range(pos, pos + num_elements):
        if i < my_list["size"]:
            add_last(new_sublist, my_list["elements"][i])

    return new_sublist

def selection_sort(my_list, sort_crit):
    n = my_list["size"]
    for i in range(n - 1):
        min_pos = i
        for j in range(i + 1, n):
            if sort_crit(
                my_list["elements"][j],
                my_list["elements"][min_pos]):
                min_pos = j
        if min_pos != i:
            exchange(my_list, i, min_pos)
    return my_list

def default_sort_criteria(element_1, element_2):
    return element_1 < element_2

def insertion_sort(my_list, sort_crit):
    n = my_list["size"]

    for i in range(1, n):
        current = my_list["elements"][i]
        j = i - 1

        while j >= 0 and sort_crit(
            current,
            my_list["elements"][j]
        ):
            my_list["elements"][j + 1] = my_list["elements"][j]
            j -= 1

        my_list["elements"][j + 1] = current

    return my_list


def shell_sort(my_list, sort_crit):
    n = my_list["size"]
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            current = my_list["elements"][i]
            j = i

            while j >= gap and sort_crit(
                current,
                my_list["elements"][j - gap]
            ):
                my_list["elements"][j] = my_list["elements"][j - gap]
                j -= gap

            my_list["elements"][j] = current

        gap //= 2

    return my_list

def quick_sort(my_list, sort_crit):
    # Caso base
    if size(my_list) <= 1:
        return my_list
    pos_pivote = random.randint(0, size(my_list) - 1)
    pivote = get_element(my_list, pos_pivote)

    # Mover el pivote al final
    exchange(my_list, pos_pivote, size(my_list) - 1)

    # j guarda la posición donde irá el siguiente elemento menor que el pivote
    j = 0

    # i recorre la lista
    for i in range(0, size(my_list) - 1):
        # Si el elemento es menor que el pivote
        if sort_crit(get_element(my_list, i), pivote) == -1:
            
            exchange(my_list, i, j)
            j += 1

    # Poner el pivote en su posición definitiva
    exchange(my_list, j, size(my_list) - 1)

    # Recursividad
    isq = sub_list(my_list, 0, j)
    der = sub_list(my_list, j + 1, size(my_list) - j - 1)
    
    isq = quick_sort(isq, sort_crit)
    der = quick_sort(der, sort_crit)
    temp = new_list()

    # Agregar izquierda
    for i in range(size(isq)):
        add_last(temp, get_element(isq, i))

    # Agregar pivote
    add_last(temp, pivote)

    # Agregar derecha
    for i in range(size(der)):
        add_last(temp, get_element(der, i))

    return temp
