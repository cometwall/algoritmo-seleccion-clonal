# Algoritmo de Selección Clonal

Implementación de un algoritmo de selección clonal para la optimización de patrones binarios línea por línea.

## Características

- **Procesamiento línea por línea**: Cada fila de la matriz se procesa de forma independiente
- **Selección clonal**: Clonación proporcional a la aptitud de los individuos
- **Mutación adaptativa**: Inversión de bits con tasa configurable
- **Métricas de rendimiento**: Seguimiento de aptitud media, desviación estándar y mejores resultados por generación

## Parámetros Configurables

```python
POPULATION_SIZE = 50    # Tamaño de la población
GENERATIONS = 10        # Número de generaciones
CLONE_FACTOR = 5        # Factor de clonación por individuo
MUTATION_RATE = 0.01    # Tasa de mutación (probabilidad de invertir un bit)
RANDOM_SEED = 42        # Semilla aleatoria para reproducibilidad
```

## Estructura de Archivos

- `AlgoritmoG2.py` - Código principal del algoritmo
- `base265.txt` - Matriz base de entrada
- `QR4-265.txt` - Matriz objetivo a alcanzar
- `Generado.txt` - Resultado generado por el algoritmo (salida)

### Formato de archivos de datos

Los archivos de entrada/salida son matrices binarias con formato CSV:
```
1,0,1,0,1
0,1,0,1,0
...
```

## Uso

1. Asegúrate de tener Python 3.x y NumPy instalado:
```bash
pip install numpy
```

2. Coloca tus archivos de datos (`base265.txt` y `QR4-265.txt`) en el mismo directorio

3. Ejecuta el algoritmo:
```bash
python AlgoritmoG2.py
```

4. El resultado se guardará en `Generado.txt`

## Salida del Programa

El programa muestra para cada línea y generación:
- **Mejor**: Mejor aptitud de la generación
- **Media**: Aptitud promedio de la población
- **Desv**: Desviación estándar de la aptitud

Ejemplo de salida:
```
Procesando línea 1...
Generación 1: Mejor=45, Media=35.20, Desv=5.67
Generación 2: Mejor=48, Media=40.15, Desv=4.23
...
```

## Funcionamiento del Algoritmo

1. **Inicialización**: Genera una población aleatoria de individuos binarios
2. **Evaluación**: Calcula la aptitud (coincidencias con el objetivo)
3. **Clonación**: Clona individuos proporcionalmente a su aptitud
4. **Mutación**: Invierte bits aleatoriamente según `MUTATION_RATE`
5. **Selección**: Selecciona los mejores individuos para la siguiente generación
6. **Repetición**: Itera durante el número especificado de generaciones

## Métrica de Aptitud

La función de aptitud cuenta el número de coincidencias exactas (bit a bit) entre un individuo y la línea objetivo. Valores más altos indican mejor ajuste.

## Reproducibilidad

El algoritmo utiliza semillas aleatorias fijas (`RANDOM_SEED`) para garantizar resultados reproducibles en múltiples ejecuciones.

## Licencia

Este proyecto está disponible para uso educativo y de investigación.

## Autor

Jose Martin Escobar RObles

