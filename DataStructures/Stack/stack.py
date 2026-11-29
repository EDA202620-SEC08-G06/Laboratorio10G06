"""Pila LIFO del curso implementada sobre una lista enlazada simple."""

from DataStructures.List import single_linked_list as lista


def new_stack():
    """Crea una pila vacia con el tope al inicio de la lista."""
    return lista.new_list()


def push(my_stack, element):
    """Agrega un elemento al tope y retorna la pila actualizada."""
    return lista.add_first(my_stack, element)


def pop(my_stack):
    """Retira y retorna el tope; informa un error si la pila esta vacia."""
    if is_empty(my_stack):
        raise Exception("EmptyStructureError: stack is empty")
    return lista.remove_first(my_stack)


def is_empty(my_stack):
    """Indica si la pila no contiene elementos."""
    return lista.is_empty(my_stack)


def top(my_stack):
    """Consulta el tope sin retirarlo; falla si la pila esta vacia."""
    if is_empty(my_stack):
        raise Exception("EmptyStructureError: stack is empty")
    return lista.first_element(my_stack)


def size(my_stack):
    """Retorna la cantidad de elementos de la pila."""
    return lista.size(my_stack)
