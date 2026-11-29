from DataStructures.List import list_node as node

def new_list():
    newlist = {
        "first": None,
        "last": None,
        "size": 0
    }
    return newlist

def add_first(my_list,element):
    new_first = {
        "info": element,
        "next": my_list["first"]
    }
    my_list["first"] = new_first
    my_list["size"] += 1
    
    if my_list["size"] == 1:
        my_list["last"] = new_first
        
    return my_list

def add_last(my_list, element):
    new = node.new_single_node(element)

    if my_list["size"] == 0:
        my_list["first"] = new
        my_list["last"] = new
    else:
        my_list["last"]["next"] = new
        my_list["last"] = new

    my_list["size"] += 1
    return my_list

def size(my_list):
    return my_list["size"]

def first_element(my_list):
    return my_list["first"]["info"]

def last_element(my_list):
    return my_list["last"]["info"]

def is_empty(my_list):
    
    empty = None
    if my_list["first"] == None:
        empty = True
    else:
        empty = False
    return empty

def delete_element(my_list, pos):
    
    if pos < 0 or pos >= size(my_list):
         raise Exception('IndexError: list index out of range')
    
    eliminado = None
    
    if pos == 0:
        eliminado = my_list["first"]
        remove_first(my_list)
        
        return eliminado
    
    actual = my_list["first"]
    
    for i in range(pos - 1):
        actual = actual["next"]
        
    eliminado = actual
    actual["next"] = actual["next"]["next"]
    my_list["size"] -= 1
    
    return eliminado

def remove_first(my_list):
    
    if my_list["size"] == 0:
        raise Exception('IndexError: list index out of range')
    
    eliminado = my_list["first"]["info"]

    if my_list["size"] == 1:
        my_list["first"] = None
        my_list["last"] = None
        my_list["size"] -= 1
        return eliminado
            
    my_list["first"] = my_list["first"]["next"]
    my_list["size"] -= 1
    return eliminado
    
def remove_last(my_list):
    
    if my_list["size"] == 0:
        raise Exception('IndexError: list index out of range')
    
    eliminado = None
    
    if my_list["size"] == 1:
        eliminado = my_list["first"]["info"]
        my_list["first"] = None
        my_list["last"] = None
        my_list["size"] -= 1
    else:
        actual = my_list["first"]
        for i in range(my_list["size"]-2):
            actual = actual["next"]
        eliminado = actual["info"]
        actual["next"] = None
        my_list["last"] = actual
        my_list["size"] -= 1
        
    return eliminado

def insert_element(my_list, element, pos):
    new = {}
    
    if pos < 0 or pos >= size(my_list):
             raise Exception('IndexError: list index out of range')
    else:
        actual = my_list["first"]
        for i in range(pos - 1):
            actual = actual["next"]
    
    new["info"] = element
    new["next"] = actual["next"]
    actual["next"] = new
    return my_list

def change_info(my_list, pos, new_info):
    actual = my_list["first"]
    if pos < 0 or pos >= size(my_list):
                 raise Exception('IndexError: list index out of range')
    else:
        for i in range(pos):
         actual = actual["next"]
    actual["info"] = new_info
    
    return my_list

def exchange(my_list, pos_1, pos_2):
    
    if pos_1 < 0 or pos_1 >= size(my_list):
        raise Exception('IndexError: list index out of range')
    if pos_2 < 0 or pos_2 >= size(my_list):
        raise Exception('IndexError: list index out of range')
    
    actual_1 = my_list["first"]
    actual_2 = my_list["first"]
    
    temp_1 = {}
    temp_2 = {}
    
    for i in range(pos_1):
        actual_1 = actual_1["next"]
    temp_1 = actual_1.copy()
    
    for i in range(pos_2):
        actual_2 = actual_2["next"]
    temp_2 = actual_2.copy()
    
    actual_1["info"] = temp_2["info"]
    actual_2["info"] = temp_1["info"]
    return my_list
    
def sub_list(my_list, pos, num_elements):
    if pos < 0 or pos >= size(my_list):
        raise Exception('IndexError: list index out of range')
    sublist = {
        "first": None,
        "last": None,
        "size": 0
    }
    actual = my_list["first"]
    for i in range(pos):
        actual = actual["next"]
    for i in range(num_elements):
        add_last(sublist, actual["info"])
        actual = actual["next"]
    return sublist
        
def get_element(my_list, pos):
    searchpos = 0
    node = my_list["first"]
    while searchpos < pos:
        node = node["next"]
        searchpos += 1
    return node["info"]

def is_present(my_list, element, cmp_function):
    is_in_array = False
    temp = my_list["first"]
    count = 0
    while not is_in_array and temp is not None:
        if cmp_function(element, temp["info"]) == 0:
            is_in_array = True
        else:
            temp = temp["next"]
            count += 1
    if not is_in_array:
        count = -1
    return count


def default_function(element_1, element_2):
    """Compara dos elementos: cero si son iguales, uno si el primero es mayor."""
    if element_1 == element_2:
        return 0
    elif element_1 > element_2:
        return 1
    else:
        return -1
