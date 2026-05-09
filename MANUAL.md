# Manual paso a paso para levantar el proyecto

## 1. Requisitos previos

Debe tener instalado:

- Python 3.10 o superior.
- Visual Studio Code o cualquier editor de código.
- Git, si desea subir el proyecto a GitHub.

Este proyecto usa `Tkinter` para la interfaz gráfica. `Tkinter` normalmente viene incluido con Python en Windows.

La única librería externa incluida en `requirements.txt` es `pytest`, usada para ejecutar las pruebas mínimas.

---

## 2. Abrir el proyecto

Descomprimir el archivo `.zip` y abrir la carpeta `cola_impresion` en Visual Studio Code.

Estructura del proyecto:

```text
cola_impresion/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── queue_custom.py
│   ├── print_task.py
│   ├── printer.py
│   ├── simulation.py
│   └── interface.py
│
├── tests/
│   └── test_project.py
│
├── README.md
├── MANUAL.md
└── requirements.txt
```

---

## 3. Crear el entorno virtual

Abrir PowerShell dentro de la carpeta del proyecto y ejecutar:

```powershell
python -m venv venv
```

También puede usar:

```powershell
py -m venv venv
```

---

## 4. Activar el entorno virtual

En PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Si PowerShell muestra error de permisos, ejecutar:

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Luego volver a activar:

```powershell
.\venv\Scripts\Activate.ps1
```

---

## 5. Instalar las librerías necesarias

Con el entorno virtual activado, ejecutar:

```powershell
pip install -r requirements.txt
```

Esto instalará `pytest`, necesario para correr las pruebas mínimas.

---

## 6. Ejecutar el proyecto

Desde la carpeta principal del proyecto, ejecutar:

```powershell
python -m src.main
```

También puede usar:

```powershell
py -m src.main
```

Al ejecutarlo, se abrirá una interfaz gráfica donde podrá:

1. Ingresar el ID del trabajo.
2. Ingresar la cantidad de páginas.
3. Ingresar el momento de llegada.
4. Agregar trabajos a la lista.
5. Configurar la velocidad de la impresora.
6. Ejecutar la simulación.
7. Ver la línea de tiempo y las métricas finales.

---

## 7. Ejemplo de datos para probar

Puede ingresar los siguientes trabajos:

| ID | Páginas | Llegada |
|---|---:|---:|
| T1 | 10 | 0 |
| T2 | 5 | 1 |
| T3 | 8 | 2 |
| T4 | 3 | 5 |

Velocidad recomendada de la impresora:

```text
5 páginas por minuto
```

Luego presione el botón `Ejecutar simulación`.

---

## 8. Ejecutar pruebas mínimas

Desde la carpeta principal del proyecto, con el entorno virtual activado, ejecutar:

```powershell
pytest
```

Las pruebas incluidas validan:

- funcionamiento de `Queue`;
- orden FIFO;
- procesamiento de trabajos;
- cálculo básico de métricas;
- simulación sin trabajos.

---

## 9. Validaciones incluidas

El sistema valida:

- que el identificador del trabajo no esté vacío;
- que la cantidad de páginas sea mayor que cero;
- que el momento de llegada no sea negativo;
- que la velocidad de impresión sea mayor que cero;
- que existan trabajos antes de ejecutar la simulación;
- que los datos numéricos sean válidos.

---

## 10. Preparar el video para la entrega

El video debe durar máximo 3 minutos y debe mostrar:

1. La estructura del código.
2. La clase `Queue`.
3. La clase `PrintTask`.
4. La clase `Printer`.
5. La ejecución funcional de la interfaz.
6. Las métricas finales.

Luego debe subirse a Google Drive con permisos de lectura.

---

## 11. Subir a GitHub

Desde la carpeta del proyecto, ejecutar:

```powershell
git init
git add .
git commit -m "Proyecto simulacion cola de impresion"
git branch -M main
git remote add origin URL_DE_SU_REPOSITORIO
git push -u origin main
```

Reemplazar `URL_DE_SU_REPOSITORIO` por el enlace real del repositorio creado en GitHub.

---

## 12. Contenido recomendado para el PDF

El PDF de entrega debe incluir:

1. Descripción breve del proyecto.
2. Explicación de cómo funciona la simulación.
3. Explicación de cómo se usó la estructura `Queue`.
4. Clases implementadas.
5. Métricas calculadas.
6. Indicar que se usó interfaz gráfica con Tkinter.
7. Validaciones realizadas.
8. Pruebas mínimas realizadas.
9. Link al video de Google Drive.
10. Link al repositorio público de GitHub.

---

## 13. Comando rápido de ejecución

Después de instalar todo, el comando principal es:

```powershell
python -m src.main
```
