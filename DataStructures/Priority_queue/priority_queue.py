from DataStructures.List import array_list as lt
from DataStructures.List import array_list as al
from DataStructures.Priority_queue import pq_entry as pqe


def default_compare_lower_value(value1, value2):
    return pqe.get_priority(value1) <= pqe.get_priority(value2)


def default_compare_higher_value(value1, value2):
    return pqe.get_priority(value1) >= pqe.get_priority(value2)


def new_heap(is_min_pq=True):
    if is_min_pq:
        cmp_function = default_compare_lower_value
    else:
        cmp_function = default_compare_higher_value

    elements = lt.new_list()
    lt.add_last(elements, None)

    return {
        "elements": elements,
        "size": 0,
        "cmp_function": cmp_function
    }


def size(my_heap):
    return my_heap["size"]


def is_empty(my_heap):
    return my_heap["size"] == 0


def exchange(my_heap, pos1, pos2):
    lt.exchange(my_heap["elements"], pos1, pos2)


def priority(my_heap, parent, child):
    return my_heap["cmp_function"](parent, child)


def swim(my_heap, pos):
    while pos > 1:
        parent = pos // 2

        if priority(
            my_heap,
            lt.get_element(my_heap["elements"], pos),
            lt.get_element(my_heap["elements"], parent)
        ):
            exchange(my_heap, pos, parent)
            pos = parent
        else:
            break

def insert(my_heap, priority, value):
    new_entry = pqe.new_pq_entry(priority, value)

    lt.add_last(my_heap["elements"], new_entry)
    my_heap["size"] += 1

    swim(my_heap, my_heap["size"])
    return my_heap


def sink(my_heap, pos):
    izq = pos * 2
    der = (pos * 2) + 1

    menor = pos

    if izq <= my_heap["size"]:
        if priority(
            my_heap,
            al.get_element(my_heap["elements"], izq),
            al.get_element(my_heap["elements"], menor)
        ):
            menor = izq

    if der <= my_heap["size"]:
        if priority(
            my_heap,
            al.get_element(my_heap["elements"], der),
            al.get_element(my_heap["elements"], menor)
        ):
            menor = der

    if menor != pos:
        exchange(my_heap, pos, menor)
        sink(my_heap, menor)

    return my_heap


def remove(my_heap):
    if is_empty(my_heap):
        return None

    elem = al.get_element(my_heap["elements"], 1)

    exchange(my_heap, 1, my_heap["size"])
    al.remove_last(my_heap["elements"])
    my_heap["size"] -= 1

    if not is_empty(my_heap):
        sink(my_heap, 1)

    return pqe.get_value(elem)


def get_first_priority(my_heap):
    if is_empty(my_heap):
        return None

    return pqe.get_value(al.get_element(my_heap["elements"], 1))


def is_present_value(my_heap, value):
    for pos in range(1, size(my_heap) + 1):
        elem = al.get_element(my_heap["elements"], pos)

        if pqe.get_value(elem) == value:
            return pos

    return -1


def contains(my_heap, value):
    return is_present_value(my_heap, value) != -1


def improve_priority(my_heap, priority, value):
    pos = is_present_value(my_heap, value)

    if pos != -1:
        elem = al.get_element(my_heap["elements"], pos)
        pqe.set_priority(elem, priority)
        swim(my_heap, pos)

    return my_heap
