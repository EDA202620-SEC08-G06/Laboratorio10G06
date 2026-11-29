import math
import random

from DataStructures.List import array_list as al
from DataStructures.Map import map_entry as me
from DataStructures.Map import map_functions as mf


MARCADOR_ELIMINADO = "__EMPTY__"


def new_map(num_elements, load_factor, prime=109345121):
    capacidad = mf.next_prime(math.ceil(num_elements / load_factor))
    mapa = {
        "prime": prime,
        "capacity": capacidad,
        "scale": random.randint(1, prime - 1),
        "shift": random.randint(0, prime - 1),
        "table": al.new_list(),
        "current_factor": 0,
        "limit_factor": load_factor,
        "size": 0
    }
    for _ in range(capacidad):
        al.add_last(mapa["table"], me.new_map_entry(None, None))
    return mapa


def size(my_map):
    return my_map["size"]


def is_empty(my_map):
    return my_map["size"] == 0


def default_compare(key, element):
    if key == me.get_key(element):
        return 0
    if key > me.get_key(element):
        return 1
    return -1


def is_available(table, pos):
    elemento = al.get_element(table, pos)
    return me.get_key(elemento) is None or me.get_key(elemento) == MARCADOR_ELIMINADO


def find_slot(my_map, key, hash_value):
    primera_eliminada = -1
    capacidad = my_map["capacity"]
    for desplazamiento in range(capacidad):
        posicion = (hash_value + desplazamiento) % capacidad
        entrada = al.get_element(my_map["table"], posicion)
        if is_available(my_map["table"], posicion):
            if me.get_key(entrada) is None:
                if primera_eliminada != -1:
                    return False, primera_eliminada
                return False, posicion
            if primera_eliminada == -1:
                primera_eliminada = posicion
            continue
        if default_compare(key, entrada) == 0:
            return True, posicion
    return False, primera_eliminada


def put(my_map, key, value):
    posicion_inicial = mf.hash_value(my_map, key)
    ocupada, posicion = find_slot(my_map, key, posicion_inicial)
    if ocupada:
        entrada = al.get_element(my_map["table"], posicion)
        me.set_value(entrada, value)
        return my_map
    if posicion == -1:
        rehash(my_map)
        return put(my_map, key, value)
    entrada = me.new_map_entry(key, value)
    al.change_info(my_map["table"], posicion, entrada)
    my_map["size"] += 1
    my_map["current_factor"] = my_map["size"] / my_map["capacity"]
    if my_map["current_factor"] > my_map["limit_factor"]:
        rehash(my_map)
    return my_map


def get(my_map, key):
    posicion_inicial = mf.hash_value(my_map, key)
    ocupada, posicion = find_slot(my_map, key, posicion_inicial)

    if not ocupada:
        return None

    entrada = al.get_element(my_map["table"], posicion)
    return me.get_value(entrada)


def contains(my_map, key):
    posicion_inicial = mf.hash_value(my_map, key)
    ocupada, _ = find_slot(my_map, key, posicion_inicial)
    return ocupada


def remove(my_map, key):
    posicion_inicial = mf.hash_value(my_map, key)
    ocupada, posicion = find_slot(my_map, key, posicion_inicial)
    if ocupada:
        entrada = me.new_map_entry(MARCADOR_ELIMINADO, MARCADOR_ELIMINADO)
        al.change_info(my_map["table"], posicion, entrada)
        my_map["size"] -= 1
        my_map["current_factor"] = my_map["size"] / my_map["capacity"]
    return my_map


def rehash(my_map):
    nueva_capacidad = mf.next_prime(my_map["capacity"] * 2)
    nuevo_mapa = new_map(
        my_map["capacity"] * 2,
        1,
        mf.next_prime(max(my_map["prime"], nueva_capacidad))
    )
    nuevo_mapa["limit_factor"] = my_map["limit_factor"]
    for posicion in range(my_map["capacity"]):
        entrada = al.get_element(my_map["table"], posicion)
        if not is_available(my_map["table"], posicion):
            put(nuevo_mapa, me.get_key(entrada), me.get_value(entrada))
    my_map.clear()
    my_map.update(nuevo_mapa)
    return my_map


def key_set(my_map):
    llaves = al.new_list()
    for posicion in range(my_map["capacity"]):
        entrada = al.get_element(my_map["table"], posicion)
        if not is_available(my_map["table"], posicion):
            al.add_last(llaves, me.get_key(entrada))
    return llaves


def value_set(my_map):
    valores = al.new_list()
    for posicion in range(my_map["capacity"]):
        entrada = al.get_element(my_map["table"], posicion)
        if not is_available(my_map["table"], posicion):
            al.add_last(valores, me.get_value(entrada))
    return valores
