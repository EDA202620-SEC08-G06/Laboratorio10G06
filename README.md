# Laboratorio 10

[![Contributors][laboratorio-10-contributors-shield]][laboratorio-10-contributors-url]
[![Forks][laboratorio-10-forks-shield]][laboratorio-10-forks-url]
[![Stargazers][laboratorio-10-stars-shield]][laboratorio-10-stars-url]
[![Issues][laboratorio-10-issues-shield]][laboratorio-10-issues-url]
[![License][laboratorio-10-license-shield]][laboratorio-10-license-url]

Este es el repositorio del décimo laboratorio. Su objetivo es trabajar con grafos dirigidos, DFS, BFS y Dijkstra, usando los TAD del curso e integrándolos en la vista y la lógica de la aplicación.

Este repositorio forma parte del marco docente de estructura de datos y algoritmos (#EDA) de la Universidad de los Andes. El repositorio fue desarrollado por profesores y personal de la facultad en Departamento de Ingenieria de Sistemas y Computación (#DISC).

**Tabla de contenido**

1. [Sample Graph](#laboratorio-10)
   1. [Miembros](#Miembros)
   1. [Acerca del proyecto](#Acerca-del-proyecto)
      1. [Estructura](#Estructura)
   1. [Uso](#Uso)
   1. [Contacto y Soporte](#Contacto-y-Soporte)
   1. [Contribuir](#Contribuir)
   1. [Licencia](#Licencia)
   1. [Autores y Reconocimiento](#Autores-y-Reconocimiento)

## Miembros

| Integrante G06 | Código | Correo | Asignación inicial | Aporte publicado incorporado |
|---|---|---|---|---|
| Álvaro Manuel Estupiñán Peñuela | 202610741 | am.estupinan@uniandes.edu.co | Grafo y estadísticas | `digraph.py`, totales y ranking por grado de salida, opción 2 y TAD adicionales |
| Alejandro Góngora Salazar | 202611309 | a.gongora@uniandes.edu.co | Consultas DFS/BFS | Funciones de lógica y vistas de las opciones 3 y 4 |
| Santiago Pinzón Rojas | 202525885 | s.pinzonr23@uniandes.edu.co | Dijkstra y opción 5 | Infraestructura DISC reutilizada, Stack, `dijsktra.py`, consulta y vista de la opción 5 |

Durante la integración local, Santiago completó Queue, DFS y BFS con asistencia
de Codex, corrigió los transbordos bidireccionales y los contratos del grafo,
adaptó la orientación de las pilas DFS/BFS en la vista y habilitó el límite de
recursión de la plantilla al ejecutar `main.py`. Estas implementaciones y
correcciones nuevas no se atribuyen a Alejandro ni a Álvaro. Los tres aportes
originales se conservan mediante merges; las colisiones de List y Map se
resolvieron conservando las versiones completas de la infraestructura D (`7c0ff72`).

[Volver al inicio](#laboratorio-10)

## Acerca del proyecto

Este repositorio plantilla se usa en los laboratorios del curso de estructuras de datos y algoritmos (#EDA) en Uniandes.

**IMPORTANTE** Este es un trabajo en progreso y es parte de un marco pedagógico para estudiantes universitarios de pregrado en la Universidad de los Andes. Este proyecto NO está pensado como un proyecto de código fuente completamente funcional.

[Volver al inicio](#laboratorio-10)

### Estructura

Este repositorio de laboratorio tiene cuatro partes principales:

1. [DataStructures:](./DataStructures) Carpeta con la estructura base para el desarrollo de las estructura de los estudiantes. Para obtener más información sobre su implementación, visite el [Data Structures Documentation][data-struc-url].
1. [App:](./App) Carpeta con los scripts de Python para ejecutar la aplicación. Aquí los estudiantes implementan su código para completar las instrucciones de laboratorio.
1. [Data:](./Data) Carpeta con archivos de datos CSV para cargar en la aplicación. Aquí los estudiantes agregan los archivos de datos proporcionados por el personal del curso para completar el laboratorio.
1. [Docs:](./Docs) Carpeta con el informe, tabla de datos y otra documentación. Aquí los estudiantes agregan su informe de proyecto, tablas de datos y otros archivos para complementar su implementación de código.

[Volver al inicio](#laboratorio-10)

## Uso

Para usar esta plantilla, debe seguir los pasos a continuación:

- Lea las instrucciones oficiales de laboratorio publicadas en el sitio oficial del curso en [BrightSpace][BrightSpace-url].
- Descargue el conjunto de datos oficial del laboratorio desde el sitio oficial del curso en [BrightSpace] [BrightSpace-url].
- Ubique `bus_routes_14000.csv` y `bus_stops.csv` en [Data](./Data); permanecen ignorados por Git.
- Desde la raíz de este repositorio, ejecute `python -B main.py`. Seleccione primero 1 para cargar y luego las opciones 2–5. Las consultas reciben identificadores completos, por ejemplo `22239-243` y `52039-13`, conservando los ceros iniciales.
- La opción 2 ordena por grado de salida; DFS encuentra un camino, BFS minimiza arcos y Dijkstra minimiza la suma de pesos no negativos. Los transbordos entre servicios de una misma parada tienen peso cero en ambos sentidos.
- Se conserva la carga del starter por filas consecutivas del mismo servicio y dirección. Los CSV contienen saltos de secuencia y cuatro distancias iniciales vacías (filas 8105, 8141, 9728 y 11790, contando el encabezado); estas últimas usan la conversión a cero ya existente en el starter. Las distancias calculadas corresponden a ese modelo.
- La opción 6 con Folium sigue pendiente y es opcional. El informe **DEBE SER** en PDF para la entrega, pero aún no se ha generado: faltan la aprobación de las observaciones 7 y 8 y su incorporación conservando las respuestas 1–6 aprobadas.

[Volver al inicio](#laboratorio-10)

## Contacto y Soporte

Para más información y contactarnos, utilice los siguientes enlaces:

- Repositorio Oficial [Data Structures Documentation][data-struc-url].

Si necesita más información, póngase en contacto con nosotros [en este correo](mailto:isis1225@uniandes.edu.co)

[Volver al inicio](#laboratorio-10)

## Contribuir

Las contribuciones son las que hacen que la comunidad de código abierto sea un lugar increíble para aprender, inspirar y crear. **Agradecemos cualquier** contribución que hagas.

Si tiene una sugerencia para mejorar el proyecto, bifurque (Fork) el repositorio y cree una solicitud de extracción (Pull Request). También puede simplemente abrir un problema con la etiqueta "mejora".
¡No olvides resaltar el proyecto marcando la estrella! ¡Gracias de nuevo!

1. Bifurcar (Fork) el proyecto.
2. Crear la rama (Branch) de la funcionalidad (`git checkout -b funcionalidad/increibleFuncionalidad`).
3. Confirme (Commit) sus cambios (`git commit -m adicionar una nueva funcionalidad'`).
4. Empuje (Push) los cambios a la rama (`git push origin funcionalidad/increibleFuncionalidad `).
5. Abrir una solicitud de extracción (Pull Request).

[Volver al inicio](#laboratorio-10)

## Licencia

Copyright 2020, Departamento de sistemas y Computación, Universidad de Los Andes.
Desarrollado para la clase _"ISIS1225 - Estructuras de Datos y Algoritmos"_ o _"ISIS1225 - Data Structure and Algorithms"_ en inglés.

Este programa es software libre: puede redistribuirlo y/o modificarlo bajo los términos de la Licencia Pública General de GNU publicada por Free Software Foundation, ya sea la versión 3 de la Licencia, o (a su elección) cualquier versión posterior.

Este programa se distribuye con la esperanza de que sea útil, pero SIN NINGUNA GARANTÍA, sin siquiera la garantía implícita de COMERCIABILIDAD o IDONEIDAD PARA UN PROPÓSITO PARTICULAR. Ver el [GNU General Public License](LICENSE) Para obtener más información, vaya a [GNU ORG][gnu-url].

[Volver al inicio](#laboratorio-10)

<!-- ACKNOWLEDGMENTS -->

## Autores y Reconocimiento

- [Dario Correal][dariocorreal-url] es el autor original y desarrollador principal de la librería.
- [Santiago Arteaga][phillipus85-url] es colaborador y administrador de repositorios.
- [Luis Florez][le99-url] es colaborador y desarrolló los ejemplos y tutoriales para la librería.
- [Lindsay Pinto][lindsayPinto-url] es colaboradora y desarrolló modificaciones para el laboratorio.
- [Cristóbal Arroyo][crola1702-url] es colaborador y desarrolló modificaciones para el laboratorio.

[Volver al inicio](#laboratorio-10)

[data-struc-url]: https://isis1225devs.github.io/ISIS1225-Structure-Documentation/
[uniandes-url]: https://cursos.virtual.uniandes.edu.co/isis1225/
[organization-url]: https://github.com/ISIS1225DEVS/
[disclib-url]: https://github.com/ISIS1225DEVS/ISIS1225-Lib
[demo-url]: https://github.com/ISIS1225DEVS/ISIS1225-Examples
[bugs-url]: https://github.com/ISIS1225DEVS/ISIS1225-Lib/issues
[issues-url]: https://github.com/ISIS1225DEVS/ISIS1225-Lib/issues
[gnu-url]: http://www.gnu.org/licenses/
[dariocorreal-url]: https://github.com/dariocorreal
[phillipus85-url]: https://github.com/phillipus85
[le99-url]: https://github.com/le99
[lindsayPinto-url]: https://github.com/LindsayPinto
[crola1702-url]: https://github.com/Crola1702
[laboratorio-10-contributors-shield]: https://img.shields.io/github/contributors/ISIS1225DEVS/ISIS1225-laboratorio-10.svg?style=for-the-badge
[laboratorio-10-contributors-url]: https://github.com/ISIS1225DEVS/ISIS1225-laboratorio-10/graphs/contributors
[laboratorio-10-forks-shield]: https://img.shields.io/github/forks/ISIS1225DEVS/ISIS1225-laboratorio-10.svg?style=for-the-badge
[laboratorio-10-forks-url]: https://github.com/ISIS1225DEVS/ISIS1225-laboratorio-10/network/members
[laboratorio-10-stars-shield]: https://img.shields.io/github/stars/ISIS1225DEVS/ISIS1225-laboratorio-10.svg?style=for-the-badge
[laboratorio-10-stars-url]: https://github.com/ISIS1225DEVS/ISIS1225-laboratorio-10/stargazers
[laboratorio-10-issues-shield]: https://img.shields.io/github/issues/ISIS1225DEVS/ISIS1225-laboratorio-10.svg?style=for-the-badge
[laboratorio-10-issues-url]: https://github.com/ISIS1225DEVS/ISIS1225-laboratorio-10/issues
[laboratorio-10-license-shield]: https://img.shields.io/badge/License-GPLv3-blue.svg?style=for-the-badge
[laboratorio-10-license-url]: https://github.com/ISIS1225DEVS/ISIS1225-laboratorio-10/blob/master/LICENSE
[laboratorio-10-bugs-url]: https://github.com/ISIS1225DEVS/ISIS1225-laboratorio-10/issues
[laboratorio-10-issues-url]: https://github.com/ISIS1225DEVS/ISIS1225-laboratorio-10/issues
[contributors-shield]: https://img.shields.io/github/contributors/ISIS1225DEVS/ISIS1225-Lib.svg?style=for-the-badge
[BrightSpace-url]: https://bloqueneon.uniandes.edu.co/d2l/home
