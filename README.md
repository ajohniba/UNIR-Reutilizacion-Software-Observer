# UNIR – Reutilización de Software · Observer

Actividad II: Laboratorio de patrones de comportamiento. Simulación de un sistema de noticias con cuatro reporteros, un publicador y tres canales (Web, TV y App). Implementación manual en Python, sin paquetes externos.

## Requisitos y ejecución

Python 3.10 o superior (validado con Python 3.13.5). Ejecutar desde la raíz del proyecto:

```bash
python main.py
python main.py --interactive
python -m unittest discover -s tests -v
```

El primer comando usa titulares predeterminados; el segundo solicita cuatro titulares por consola (una entrada vacía conserva el titular predeterminado). En Windows también puede utilizarse `py -3` en lugar de `python`. Si la terminal no muestra correctamente los caracteres, utilizar UTF-8 (`python -X utf8 main.py`).

## Arquitectura

| Componente | Responsabilidad |
|---|---|
| `News` | Evento inmutable con identidad del reportero y titular. |
| `NewsObserver` | Contrato abstracto `update(news)` basado en `ABC`. |
| `NewsPublisher` | Sujeto observable: `subscribe`, `unsubscribe`, `publish`. |
| `Reporter` | Genera el evento y delega su publicación. Se crean cuatro instancias. |
| `WebObserver`, `TVObserver`, `MobileAppObserver` | Observadores concretos que muestran los titulares en consola. |
| `main.py` | Composición de objetos y escenarios de simulación. |

El publicador conoce el contrato abstracto, no los canales concretos. La notificación es síncrona (push), por orden de registro, sin almacenar noticias. El alta repetida de la misma instancia y la baja de un observador ausente no tienen efecto. Se recorre una instantánea de la lista para que las modificaciones de suscripción durante una publicación se apliquen a la siguiente. No hay concurrencia, reintentos ni aislamiento de excepciones: un fallo en un observador interrumpe esa publicación.

## Escenario de demostración

| Reportero | Observadores activos (orden) |
|---|---|
| 1 | Web, TV, App |
| 3 | Web |
| 2 | Web, App |
| 4 | Web, App, TV |

La secuencia reproduce los dos ejemplos del enunciado y completa la simulación con los otros dos reporteros. Los titulares son ficticios o ejemplos del ejercicio.

## UML

**Diagrama de clases** — estructura estática y contrato Observer.

![Diagrama de clases Observer](diagramas_uml/UML_Observer.png)

**Diagrama de objetos** — cuatro reporteros y tres observadores registrados inicialmente. Los nombres `reporter1` a `reporter4` identifican las cuatro instancias del listado `reporters` en `main.py`.

![Diagrama de objetos](diagramas_uml/UML_Instancias.png)

Los dos diagramas tienen su correspondiente archivo `.drawio` editable, que puede abrirse en [diagrams.net](https://app.diagrams.net/). Los PNG representan la misma geometría y elementos de los XML editables.

## Pruebas y evidencias

`tests/test_observer.py` contiene 12 pruebas: contrato abstracto, canales, duplicados, simulación interactiva, distribución múltiple, inmutabilidad, identidad del reportero, reincorporación, salida exacta, modificación de suscripción durante una publicación, cancelación y caso sin suscriptores.

Las salidas originales de los procesos se conservan en `evidencias/ejecucion.txt`, `evidencias/pruebas.txt` y `evidencias/ejecucion_interactiva.txt`; los PNG son representaciones gráficas de esas salidas capturadas, no capturas de una terminal gráfica. `documentacion/` contiene la memoria académica.

## Estructura

```text
main.py
src/                 # Clases de dominio y patrón
tests/               # Pruebas unittest
diagramas_uml/        # Draw.io y PNG
evidencias/           # Salidas reales de ejecución
documentacion/        # Memoria académica Word
```


