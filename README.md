# Documentación del Proyecto de Análisis y Limpieza de Datos Migratorios

## Autores:
| **Nombre** | **Cód. estudiantil** |
| -- | -- |
| Julieth Shirley Cruz Posada | 1722123890 |
| José Gabriel Andrade Vargas | 1722123743 |
| Valentina Bahamón Cordón | 1722123626 |
| José Mateo Rojas Gutiérrez | 1722123839 |
_Corporación Universitaria del Huila - CORHUILA_


## 1. Descripción General

Este proyecto tiene como propósito depurar, estructurar y analizar un conjunto de datos relacionado con registros migratorios en Colombia entre 2020 y 2025.  
El archivo original presentaba inconsistencias típicas de datos administrativos:

- formatos irregulares,  
- valores faltantes,  
- registros duplicados,  
- columnas mal estructuradas o ambiguas,  
- errores tipográficos en variables categóricas.

El objetivo principal fue transformar estos datos crudos en un dataset confiable y apto para análisis exploratorios, generación de visualizaciones y construcción de futuros modelos analíticos.

---

## 2. Proceso de Limpieza

El proceso de limpieza incluyó varias fases técnicas orientadas a garantizar calidad, coherencia y utilidad analítica.

### 2.1 Estandarización de Fechas

Las fechas fueron convertidas a formato datetime y luego descompuestas en:

- año  
- mes  
- día  

lo que permitió habilitar análisis temporales detallados y detectar patrones anuales o estacionales.

### 2.2 Tratamiento de Duplicados

Se identificaron y eliminaron duplicados para evitar distorsiones en las estadísticas descriptivas y sesgos en las visualizaciones.

### 2.3 Normalización de Tipos de Datos

Se revisaron los tipos de datos en todas las columnas:

- conversión correcta de edades a valores numéricos,  
- limpieza y estandarización de variables categóricas,  
- reemplazo de valores inválidos por NaN,  
- verificación de consistencia semántica.

Esto garantizó compatibilidad con librerías como pandas, numpy, seaborn y matplotlib.

### 2.4 Revisión y Corrección de Categorías

Se inspeccionaron variables como:

- nacionalidad  
- ciudad  
- frontera o punto de ingreso  

corrigiendo errores comunes como variaciones ortográficas, uso inconsistente de mayúsculas/minúsculas, caracteres especiales y categorías duplicadas.

---

## 3. Análisis Exploratorio (EDA)

El análisis exploratorio se centró en las dimensiones más relevantes del fenómeno migratorio:

- distribución de edades  
- tendencia temporal mensual y anual  
- distribución por nacionalidad  
- ciudades con mayor recepción de migrantes  
- puntos de ingreso o fronteras  

Se generaron visualizaciones que facilitan la identificación de patrones y comportamientos generales del flujo migratorio.

---

## 4. Matriz de Correlación

Se construyó una matriz de correlación utilizando el coeficiente de Pearson para las variables numéricas:

- edad  
- año  
- mes  
- día  

Los resultados mostraron correlaciones extremadamente bajas, lo cual indica que:

- la edad no depende del año, mes o día del registro  
- los componentes temporales son estadísticamente independientes entre sí  
- no existen relaciones lineales significativas entre las variables evaluadas  

Este hallazgo evita suposiciones infundadas y permite enfocar los análisis en variables más relevantes (como ciudad, nacionalidad y grupo etario).

---

## 5. Valor Agregado al Dataset

El proyecto l

