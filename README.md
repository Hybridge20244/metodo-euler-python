# Método de Euler vs Solución Analítica

Este repositorio contiene la resolución analítica y la aproximación numérica mediante el **Método de Euler** para una ecuación diferencial ordinaria (EDO) de primer orden separable.

## El Problema

Se plantea la siguiente ecuación diferencial con valores iniciales:

$$\frac{dy}{dt} = -2ty, \quad y(0) = 1$$

El objetivo es aproximar el valor de $y(t)$ en el intervalo $t \in [0, 1]$ usando un tamaño de paso $h = 0.2$.

## 1. Solución Analítica (Exacta)

La ecuación es separable, por lo que podemos reescribirla e integrar a ambos lados:

$$\int \frac{1}{y} \, dy = \int -2t \, dt$$

$$\ln|y| = -t^2 + C \implies y(t) = Ae^{-t^2}$$

Aplicando la condición inicial $y(0) = 1$, obtenemos que $A = 1$. Por lo tanto, la **solución exacta** es:

$$y(t) = e^{-t^2}$$

## 2. Método Numérico (Euler)

El método de Euler utiliza la derivada en el punto actual para dar un "paso" hacia adelante mediante la fórmula:

$$y_{n+1} = y_n + h \cdot f(t_n, y_n)$$

Donde $f(t, y) = -2ty$ y $h = 0.2$.

### Resultados Obtenidos

Al ejecutar el script `main.py`, se genera la siguiente comparativa:

| t | y (Euler) | y (Exacta) | Error Absoluto |
|---|-----------|------------|----------------|
| 0.0 | 1.000000 | 1.000000 | 0.000000 |
| 0.2 | 1.000000 | 0.960789 | 0.039211 |
| 0.4 | 0.920000 | 0.852144 | 0.067856 |
| 0.6 | 0.772800 | 0.697676 | 0.075124 |
| 0.8 | 0.589419 | 0.527292 | 0.062127 |
| 1.0 | 0.400805 | 0.367879 | 0.032926 |

## Requisitos y Ejecución

Para ejecutar este código necesitas tener instalado Python 3 junto con las librerías `numpy` y `pandas`.

```bash
pip install numpy pandas
python main.py