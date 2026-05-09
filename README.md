# Simulación de cola de impresión en Python

Este proyecto desarrolla una simulación de una cola de impresión usando Python. La lógica principal utiliza una clase `Queue` implementada manualmente para manejar trabajos de impresión en orden FIFO.

## Objetivo

Simular una impresora que recibe trabajos, los coloca en una cola y los procesa en orden de llegada. Al final, el sistema muestra métricas sobre los trabajos procesados.

## Clases principales

- `Queue`: estructura de datos propia para manejar la cola.
- `PrintTask`: representa cada trabajo de impresión.
- `Printer`: representa la impresora y procesa un trabajo a la vez.
- `PrintSimulation`: controla la llegada de trabajos, procesamiento y cálculo de métricas.
- `PrintQueueApp`: interfaz gráfica con Tkinter.

## Métricas calculadas

- Cantidad total de trabajos procesados.
- Tiempo promedio de espera.
- Trabajo con mayor tiempo de espera.
- Tamaño máximo alcanzado por la cola.

## Ejecutar el proyecto

Ver el archivo `MANUAL.md` para el paso a paso completo.
