import numpy as np
import random
import statistics

# Parámetros configurables
POPULATION_SIZE = 50 # Tamaño de la población
GENERATIONS = 10 # Número de generaciones
CLONE_FACTOR = 5 # Factor de clonación
MUTATION_RATE = 0.01 # Tasa de mutación
RANDOM_SEED = 42 # Semilla aleatoria para reproducibilidad

random.seed(RANDOM_SEED) # Para reproducibilidad
np.random.seed(RANDOM_SEED) # Para reproducibilidad

# Leer archivo y convertir a matriz de bits
def read_file(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    return [list(map(int, line.strip().split(','))) for line in lines]

# Convertir matriz a texto con formato del archivo
def write_file(data, filename):
    with open(filename, 'w') as f:
        for row in data:
            f.write(','.join(map(str, row)) + '\n')

# Función de aptitud: conteo de coincidencias con la fila objetivo
def fitness(candidate, target):
    return sum([1 if c == t else 0 for c, t in zip(candidate, target)]) # Coincidencias

# Clonación proporcional a la aptitud
def clone_and_mutate(population, scores, clone_factor, mutation_rate):
    clones = [] # Lista de clones
    for individual, score in zip(population, scores): # Población y puntuaciones
        for _ in range(clone_factor): # Clonación
            clone = individual.copy() # Copia del individuo
            for i in range(len(clone)): # Mutación
                if random.random() < mutation_rate: # Si se muta
                    clone[i] = 1 - clone[i] # Invertir bit
            clones.append(clone) # Añadir a la lista de clones
    return clones

# Selección de los peores
def select_best(population, target, num_selected):
    scored = [(individual, fitness(individual, target)) for individual in population] # Población y puntuaciones
    scored.sort(key=lambda x: x[1])  # Ordenar por puntuación ascendente (peor primero)
    return [ind for ind, _ in scored[:num_selected]], [score for _, score in scored[:num_selected]] # Seleccionar los peores individuos

# Crear una población inicial aleatoria
def generate_initial_population(size, length):
    return [np.random.randint(0, 2, size=length).tolist() for _ in range(size)] # Generar población inicial aleatoria

# Ejecutar selección clonal para una sola línea
def run_clonal_selection_single_line(target_line, base_line=None):
    length = len(target_line) # Longitud de la línea
    population = generate_initial_population(POPULATION_SIZE, length) # Generar población inicial

    best_scores_over_time = [] # Lista para almacenar los mejores puntajes a lo largo del tiempo

    for generation in range(GENERATIONS): # Ciclo de generaciones
        scores = [fitness(ind, target_line) for ind in population] # Calcular puntuaciones

        mean_score = statistics.mean(scores) # Media de puntuaciones
        std_score = statistics.stdev(scores) # Desviación estándar de puntuaciones
        best_score = max(scores) # Mejor puntuación
        best_scores_over_time.append(best_score) # Almacenar mejor puntuación

        print(f"Generación {generation+1}: Mejor={best_score}, Media={mean_score:.2f}, Desv={std_score:.2f}")

        clones = clone_and_mutate(population, scores, CLONE_FACTOR, MUTATION_RATE) # Clonación y mutación
        population, _ = select_best(clones, target_line, POPULATION_SIZE) # Seleccionar los mejores de la población clonada

    final_best, final_scores = select_best(population, target_line, 1) # Seleccionar el mejor individuo final
    final_solution = final_best[0] # Mejor solución
    final_score = final_scores[0] # Mejor puntuación
    print("\nResultado final para línea:")  
    print(f"Aptitud = {final_score} de {length}")

    mean_best = statistics.mean(best_scores_over_time) # Media de mejores puntuaciones
    std_best = statistics.stdev(best_scores_over_time) # Desviación estándar de mejores puntuaciones
    print(f"Media de mejores: {mean_best:.2f}, Desv: {std_best:.2f}\n")

    return final_solution

# Ejecutar todo, línea por línea
if __name__ == '__main__':
    base_matrix = read_file('base265.txt')
    target_matrix = read_file('QR4-265.txt')
 
    result_matrix = [] # Matriz de resultados

    # Asegurarse de que las matrices tengan la misma longitud
    for i, (base_line, target_line) in enumerate(zip(base_matrix, target_matrix)):
        print(f"Procesando línea {i+1}...")
        result_line = run_clonal_selection_single_line(target_line, base_line) # Ejecutar selección clonal para cada línea
        result_matrix.append(result_line)  # Añadir resultado a la matriz de resultados

    write_file(result_matrix, 'Generado.txt')