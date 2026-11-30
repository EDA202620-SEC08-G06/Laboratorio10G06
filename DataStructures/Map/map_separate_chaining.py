from DataStructures.Map import map_entry as me
from DataStructures.Map import map_functions as mf
import random
import math
from DataStructures.List import array_list as al
from DataStructures.List import single_linked_list as sl

def new_map(num_elements, load_factor, prime=109345121):
    capacity = mf.next_prime(
        math.ceil(num_elements / load_factor)
        )
    my_map = {
        "prime": prime,
        "capacity": capacity,
        "scale": random.randint(1, prime - 1),
        "shift": random.randint(0, prime - 1),
        "table": al.new_list(),
        "current_factor": 0,
        "limit_factor": load_factor,
        "size": 0
    }

    for i in range(capacity):
        al.add_last(my_map["table"], sl.new_list())

    return my_map

def put(my_map,key,value):
    pos = mf.hash_value(my_map,key)
    lista_pos = al.get_element(my_map["table"],pos)

    elem = lista_pos["first"]
    i = 0
    encontrado = False

    while not encontrado and i < sl.size(lista_pos):
        if default_compare(key,elem["info"]) == 0:
            me.set_value(elem["info"], value)
            encontrado = True
        else:
            elem = elem["next"]
            i+=1
    if not encontrado:
        entry =  me.new_map_entry(key,value)
        sl.add_last(lista_pos, entry)

        my_map["size"] += 1
        my_map["current_factor"] = my_map["size"]/my_map["capacity"]

    if my_map["current_factor"] > my_map["limit_factor"]:
        my_map = rehash(my_map)
    return my_map

def default_compare(key, element):

   if (key == me.get_key(element)):
      return 0
   elif (key > me.get_key(element)):
      return 1
   return -1

def contains(my_map,key):
    pos = mf.hash_value(my_map,key)
    lista_pos = al.get_element(my_map["table"],pos)

    elem = lista_pos["first"]
    i = 0
    while i < sl.size(lista_pos):
        if default_compare(key,elem["info"]) == 0:
            return True
        else:
            elem = elem["next"]
            i+=1
    return False

def remove(my_map,key):
    pos = mf.hash_value(my_map,key)
    lista_pos = al.get_element(my_map["table"],pos)

    encontrado = False
    elem = lista_pos["first"]
    i = 0

    while not encontrado and i < sl.size(lista_pos):
        if default_compare(key,elem["info"]) == 0:
            encontrado = True
            sl.delete_element(lista_pos,i)
            my_map["size"] -= 1
            my_map["current_factor"] = my_map["size"]/my_map["capacity"]
        else:
            elem = elem["next"]
            i+=1
    return my_map

def get(my_map,key):
    pos = mf.hash_value(my_map,key)
    lista_pos = al.get_element(my_map["table"],pos)

    elem = lista_pos["first"]
    i = 0
    while i < sl.size(lista_pos):
        if default_compare(key,elem["info"]) == 0:
            return me.get_value(elem["info"])

        elem = elem["next"]
        i+=1
    return None

def size(my_map):
    return my_map["size"]

def is_empty(my_map):
    return my_map["size"] == 0

def key_set(my_map):
    key_list = al.new_list()

    for j in range(my_map["capacity"]):
        lista_pos = al.get_element(my_map["table"],j)
        elem = lista_pos["first"]

        for i in range(sl.size(lista_pos)):
            al.add_last(key_list, me.get_key(elem["info"]))
            elem = elem["next"]

    return key_list

def value_set(my_map):
    value_list = al.new_list()

    for j in range(my_map["capacity"]):
        lista_pos = al.get_element(my_map["table"],j)
        elem = lista_pos["first"]

        for i in range(sl.size(lista_pos)):
            al.add_last(value_list,me.get_value(elem["info"]))
            elem = elem["next"]
    return value_list

def rehash(my_map):
    nueva_capacidad = mf.next_prime(my_map["capacity"] * 2)
    new = new_map(math.ceil(nueva_capacidad * my_map["limit_factor"]),
                  my_map["limit_factor"],
                  mf.next_prime(my_map["prime"]))

    for j in range(my_map["capacity"]):
        lista_pos = al.get_element(my_map["table"], j)
        elem = lista_pos["first"]

        for i in range(sl.size(lista_pos)):
            new = put(new,
                      me.get_key(elem["info"]),
                      me.get_value(elem["info"]))
            elem = elem["next"]

    my_map.clear()
    my_map.update(new)
    return my_map
