# Practica-6-79972-78858
# 📘 **Descripción general del código**

El código presentado implementa una **calculadora de materiales para la construcción de una losa y un muro**, utilizando únicamente funcionalidades básicas del lenguaje Python. Está diseñado para ejecutarse en consola y realizar el cálculo del **volumen de concreto requerido**, así como una estimación de los materiales necesarios para fabricarlo. Esto permite al usuario obtener una aproximación del consumo de insumos de obra, útil en procesos de planeación, estimación y análisis de cantidades de obra en ingeniería civil.

## 🧩 **1. Interacción con el usuario**

El programa inicia mostrando un encabezado descriptivo y solicita al usuario que introduzca una serie de datos geométricos correspondientes a dos elementos estructurales:

### **a) Losa**

El usuario introduce:

* Largo (m)
* Ancho (m)
* Espesor (m)

Estos valores representan las dimensiones básicas de una losa superficial.

### **b) Muro**

Posteriormente se solicitan:

* Largo (m)
* Alto (m)
* Espesor (m)

Con estas dimensiones se modela un muro macizo o de concreto.

Todos los valores se capturan mediante `input()`, lo cual vuelve el programa interactivo y fácil de usar.

## 🧮 **2. Cálculo de volúmenes**

Una vez ingresados los datos, el programa procede a calcular el **volumen de concreto** requerido para ambos elementos:

[
V_{\text{losa}} = largo \times ancho \times espesor
]

[
V_{\text{muro}} = largo \times alto \times espesor
]

El cálculo del volumen total se obtiene sumando los dos resultados:

[
V_{\text{total}} = V_{\text{losa}} + V_{\text{muro}}
]

Estos cálculos representan uno de los pasos más importantes en el análisis de cantidades de obra, pues el volumen de concreto suele ser la base para determinar el consumo de materiales.

## 🧱 **3. Estimación de materiales**

Una vez conocido el volumen total, el programa estima la cantidad necesaria de los siguientes materiales:

* **Cemento (bolsas)**
* **Arena (m³)**
* **Grava (m³)**
* **Agua (litros)**

Las proporciones utilizadas son valores estándar comúnmente empleados para mezclas de concreto convencionales. Estas proporciones son:

* 7 bolsas de cemento por m³
* 0.5 m³ de arena por m³
* 0.8 m³ de grava por m³
* 150 litros de agua por m³

El programa multiplica estas cantidades por el volumen total, obteniendo así una aproximación realista del material requerido. Aunque estos valores pueden ajustarse según normas o especificaciones de obra, ofrecen una base útil para estimaciones rápidas o educativas.
## 📤 **4. Presentación clara de resultados**

Al finalizar los cálculos, el programa muestra ordenadamente:

* El volumen de la losa
* El volumen del muro
* El volumen total
* Las cantidades requeridas de cemento, arena, grava y agua

Esta salida está estructurada para que el usuario comprenda fácilmente los resultados y pueda utilizarlos de forma práctica en un contexto académico o laboral.
