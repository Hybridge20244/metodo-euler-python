import numpy as np
import pandas as pd

# 1. Definición de la ecuación diferencial dy/dt = f(t, y)
def f(t, y):
    return -2 * t * y

# 2. Solución exacta para comparar
def solucion_exacta(t):
    return np.exp(-t**2)

# 3. Parámetros de simulación
t0 = 0.0
y0 = 1.0
tn = 1.0
h = 0.2

# Inicialización de listas para almacenar los resultados
lista_t = [t0]
lista_y_euler = [y0]

# 4. Implementación del Método de Euler
t_actual = t0
y_actual = y0

while t_actual < tn:
    # Fórmula de Euler: y_{n+1} = y_n + h * f(t_n, y_n)
    y_siguiente = y_actual + h * f(t_actual, y_actual)
    t_siguiente = round(t_actual + h, 2) # Evitar errores de punto flotante
    
    lista_t.append(t_siguiente)
    lista_y_euler.append(y_siguiente)
    
    # Actualizar para la siguiente iteración
    t_actual = t_siguiente
    y_actual = y_siguiente

# 5. Cálculo de la solución exacta y errores
lista_y_exacta = [solucion_exacta(t) for t in lista_t]
errores_absolutos = [abs(e - ex) for e, ex in zip(lista_y_euler, lista_y_exacta)]

# 6. Mostrar resultados en una tabla limpia
df_resultados = pd.DataFrame({
    't': lista_t,
    'y (Euler)': lista_y_euler,
    'y (Exacta)': lista_y_exacta,
    'Error Absoluto': errores_absolutos
})

print("Resultados de la aproximación:")
print(df_resultados.to_string(index=False))