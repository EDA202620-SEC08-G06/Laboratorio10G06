"""Cola FIFO del curso sobre una lista enlazada simple."""

from DataStructures.List import single_linked_list as lista


def new_queue():
    """Crea una cola vacia."""
    return lista.new_list()


def enqueue(my_queue, element):
    """Agrega al final en tiempo constante y retorna la cola."""
    return lista.add_last(my_queue, element)


def dequeue(my_queue):
    """Retira el primero en tiempo constante; falla si la cola esta vacia."""
    if is_empty(my_queue):
        raise Exception("EmptyStructureError: queue is empty")
    return lista.remove_first(my_queue)


def peek(my_queue):
    """Consulta el primero sin retirarlo; falla si la cola esta vacia."""
    if is_empty(my_queue):
        raise Exception("EmptyStructureError: queue is empty")
    return lista.first_element(my_queue)


def is_empty(my_queue):
    """Indica si la cola no tiene elementos."""
    return lista.is_empty(my_queue)


def size(my_queue):
    """Retorna el numero de elementos en tiempo constante."""
    return lista.size(my_queue)
