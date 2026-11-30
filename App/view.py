"""
 * Copyright 2020, Departamento de sistemas y Computación
 * Universidad de Los Andes
 *
 *
 * Desarrolado para el curso ISIS1225 - Estructuras de Datos y Algoritmos
 *
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program.  If not, see <http://www.gnu.org/licenses/>.
 * Contribución de:
 *
 * Dario Correal
 *
 """


import sys
import threading
from App import logic
from DataStructures.List import array_list as al
from DataStructures.Stack import stack as pila

"""
La vista se encarga de la interacción con el usuario.
Presenta el menu de opciones  y  por cada seleccion
hace la solicitud al controlador para ejecutar la
operación seleccionada.
"""

# ___________________________________________________
#  Variables
# ___________________________________________________


servicefile = 'bus_routes_14000.csv'
stopsfile = 'bus_stops.csv'
initialStation = None

# ___________________________________________________
#  Menu principal
# ___________________________________________________


def print_menu():
    print("\n")
    print("*******************************************")
    print("Bienvenido")
    print("1- Cargar información de buses de singapur") # Clase 1: Implementar digraph básico
    print("2- Encontrar las paradas más concurridas") # Casa 1: Implementar digraph completo
    print("3- Encontrar una ruta entre dos paradas (DFS)") # Casa 1: Implementar funcionalidad dfs
    print("4- Encontrar una ruta entre dos paradas (BFS)") # Clase 2: Implementar funcionalidad bfs
    print("5- Encontrar la ruta mínima entre dos paradas") # Casa 2: Implementar dijkstra
    print("6- Mostrar en un mapa la ruta mínima entre dos paradas") # Trabajo Complementario: Mostrar ruta con folium
    print("0- Salir")
    print("*******************************************")


def option_one(cont):
    print("\nCargando información de transporte de singapur ....")
    logic.load_services(cont, servicefile, stopsfile)
    numedges = logic.total_connections(cont)
    numvertex = logic.total_stops(cont)
    print('Numero de vertices: ' + str(numvertex))
    print('Numero de arcos: ' + str(numedges))
    print('El limite de recursion actual: ' + str(sys.getrecursionlimit()))

def option_two(cont):
    """
    Imprime las 5 paradas más concurridas.
    """
    print("\nLas 5 paradas más concurridas:")

    concurrent_stops = logic.get_most_concurrent_stops(cont)

    if al.is_empty(concurrent_stops):
        print("No hay paradas para mostrar.")
        return

    for i in range(al.size(concurrent_stops)):
        stop = al.get_element(concurrent_stops, i)

        print(
            str(i + 1) + ". Parada: " + str(stop['vertex']) +
            " | Conexiones salientes: " + str(stop['degree'])
        )

def option_three(cont):
    origen = input("Identificador de origen (parada-servicio): ").strip()
    destino = input("Identificador de destino (parada-servicio): ").strip()
    resultado = logic.get_route_between_stops_dfs(cont, origen, destino)
    _imprimir_resultado_ruta(resultado, "DFS")

def option_four(cont):
    origen = input("Identificador de origen (parada-servicio): ").strip()
    destino = input("Identificador de destino (parada-servicio): ").strip()
    resultado = logic.get_route_between_stops_bfs(cont, origen, destino)
    _imprimir_resultado_ruta(resultado, "BFS")


def _imprimir_resultado_ruta(resultado, algoritmo):
    if resultado is None:
        print("No existe camino entre los vertices indicados.")
        return

    ruta = resultado["camino"]

    print("Recorrido encontrado con " + algoritmo + ":")
    servicio_anterior = None
    while not pila.is_empty(ruta):
        identificador = pila.pop(ruta)
        parada, servicio = identificador.rsplit("-", 1)
        if servicio_anterior is None:
            print("Servicio inicial: " + servicio)
        elif servicio != servicio_anterior:
            print("Cambio de servicio en la parada " + parada + ": " +
                  servicio_anterior + " -> " + servicio)
        print(identificador)
        servicio_anterior = servicio

def option_five(cont):
    # TODO: Imprimir los resultados de la opción 5
    origen = input("Identificador de origen (parada-servicio): ").strip()
    destino = input("Identificador de destino (parada-servicio): ").strip()
    resultado = logic.get_shortest_route_between_stops(cont, origen, destino)
    if resultado is None:
        print("No existe camino entre las paradas indicadas.")
        return

    recorrido = pila.new_stack()
    while not pila.is_empty(resultado["camino"]):
        pila.push(recorrido, pila.pop(resultado["camino"]))

    print("Recorrido de origen a destino:")
    servicio_anterior = None
    while not pila.is_empty(recorrido):
        identificador = pila.pop(recorrido)
        parada, servicio = identificador.rsplit("-", 1)
        if servicio_anterior is None:
            print("Servicio inicial: " + servicio)
        elif servicio != servicio_anterior:
            print("Cambio de servicio en la parada " + parada + ": " +
                  servicio_anterior + " -> " + servicio)
        print(identificador)
        servicio_anterior = servicio
    print("Distancia total: " + str(resultado["distancia"]))

def option_six(cont):
    # (Opcional) TODO: Imprimir los resultados de la opción 6
    ...


"""
Menu principal
"""


def main():
    sys.setrecursionlimit(2 ** 20)
    cont = None
    working = True
    while working:
        print_menu()
        opcion = input('Seleccione una opción para continuar\n>').strip()

        if opcion not in ('0', '1', '2', '3', '4', '5', '6'):
            print("Seleccione una opcion del menu.")
            continue
        if opcion in ('2', '3', '4', '5', '6') and cont is None:
            print("Primero cargue los datos con la opcion 1.")
            continue

        if opcion == '1':
            print("\nInicializando....")
            cont = logic.new_analyzer()
            option_one(cont)
        elif opcion == '2':
            option_two(cont)
        elif opcion == '3':
            option_three(cont)
        elif opcion == '4':
            option_four(cont)
        elif opcion == '5':
            option_five(cont)
        elif opcion == '6':
            option_six(cont)
        else:
            working = False
            print("Saliendo...")
    sys.exit(0)


if __name__ == "__main__":
    threading.stack_size(67108864)  # 64MB stack
    thread = threading.Thread(target=main)
    thread.start()
