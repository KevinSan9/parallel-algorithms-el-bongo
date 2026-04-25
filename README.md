# Análisis empírico de algoritmos de ordenamiento

Este proyecto analiza el comportamiento real de varios algoritmos clásicos:

- bubble sort  
- insertion sort  
- merge sort  
- quicksort (pivote fijo)  
- quicksort (pivote aleatorio)  

---

## Enfoque

Se evaluaron los algoritmos bajo distintos tipos de entrada:

- datos aleatorios  
- datos ordenados  
- datos inversos  
- datos casi ordenados  

Para cada caso se midió:

- tiempo de ejecución  
- uso de memoria  
- comparaciones  
- iteraciones  
- llamadas recursivas  
- profundidad de recursión  
- entropía de ejecución  

---

## Resultados principales

### Complejidad temporal

- bubble sort e insertion sort → crecimiento cuadrático  
- merge sort y quicksort → crecimiento más "lineal"

En quicksort con pivote fijo ocurre que tenemos el siguiente error:

RecursionError: maximum recursion depth exceeded

Esto demuestra que ocurre su peor caso.

---

### Estructura de ejecución

- merge sort → muchas llamadas pero balanceadas  
- quicksort → menos llamadas pero más profundas  
- quicksort_first → profundidad excesiva en datos ordenados  

---

### Entropía

Se calculó entropía.

Observaciones:

- merge sort → mayor entropía (comportamiento balanceado)  
- quicksort_random → entropía alta y estable  
- quicksort_first → menor entropía en casos malos  
- insertion → comportamiento más determinista  

Interpretación:

Podemos decir que menor entropía implica una ejecución más rígida y peor desempeño en ciertos casos.

---

## Gráficas

### Tiempo de ejecución

![random](results/plots/time_random.png)
![sorted](results/plots/time_sorted.png)

### Profundidad de recursión

![depth_random](results/plots/max_recursion_depth_random.png)
![depth_sorted](results/plots/max_recursion_depth_sorted.png)

### Comparaciones

![comparisons_random](results/plots/comparisons_random.png)

### Entropía

![entropy_random](results/plots/entropy_random.png)

---

## Ejecución rápida

### Desde la raíz del proyecto

python3 -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt

### Ejecutar todo:

python3 run_experiments.py 

python3 analyze_empirical_growth.py

python3 run_structure_experiments.py

python3 run_structure_plots.py

python3 run_entropy_experiments.py

python3 run_entropy_plots.py

---

## Estructura de carpoetas del proyecto

src/
    sorting_algorithms.py
    benchmarking.py
    plotting.py
    instrumentation.py
    entropy.py

results/
    data/
    plots/

tests/

---

## Conclusiónes rápidas

- la teoría se verifica experimentalmente  
- el comportamiento interno explica el rendimiento  
- quicksort depende críticamente del pivote (fijo o no)
- la entropía permite detectar degradaciones  

En particular, quicksort con pivote fijo puede fallar completamente en entradas ordenadas.