"""
Funciones auxiliares para el proyecto de Migración Colombia 2020-2025.
"""

import pandas as pd
import numpy as np
import re

def cargar_csv(ruta):
    """Carga un CSV y gestiona errores de archivo no encontrado."""
    try:
        df = pd.read_csv(ruta, encoding="utf-8")
        print("Archivo cargado correctamente.")
        print(f"Filas: {df.shape[0]}, Columnas: {df.shape[1]}")
        return df
    except FileNotFoundError:
        print(f"Error: El archivo en la ruta '{ruta}' no fue encontrado.")
        return None

def limpiar_nombres_columnas(df):
    """Estandariza nombres de columnas (snake_case, sin tildes)."""
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("á", "a")
        .str.replace("é", "e")
        .str.replace("í", "i")
        .str.replace("ó", "o")
        .str.replace("ú", "u")
    )
    return df

def eliminar_filas_nulas(df, columnas=None):
    """Elimina filas con nulos."""
    if columnas is None:
        return df.dropna()
    return df.dropna(subset=columnas)

def limpiar_texto(df, columnas):
    """
    Limpia columnas de texto eliminando símbolos basura.
    Convierte 'Leticia?', 'Leticia@', 'Leticia*' -> 'Leticia'.
    """
    # Regex para eliminar todo lo que NO sea letra, número o espacio.
    # Mantiene tildes y ñ.
    patron_basura = r"[^a-zA-Z0-9\sñÑáéíóúÁÉÍÓÚ]+"

    for col in columnas:
        if col in df.columns:
            df[col] = (
                df[col]
                .astype(str)
                .str.strip()
                # Reemplaza los símbolos extraños por vacío
                .str.replace(patron_basura, "", regex=True)
                .replace(["", "nan", "NaN", "None"], np.nan)
                .str.title() # Formato Título (ej: leticia -> Leticia)
            )
    return df

def normalizar_valores(df, columna, diccionario_correccion):
    """Corrige errores de tipeo específicos usando un diccionario."""
    if columna in df.columns:
        df[columna] = df[columna].replace(diccionario_correccion)
    return df

def procesar_edad(df, columna, min_edad=0, max_edad=120):
    """Convierte edad a numérico y filtra valores imposibles."""
    if columna in df.columns:
        # Primero limpiamos símbolos por si la edad viene como "24*"
        df[columna] = df[columna].astype(str).str.replace(r"[^\d]", "", regex=True)
        
        df[columna] = pd.to_numeric(df[columna], errors="coerce")
        
        df[columna] = df[columna].apply(
            lambda x: np.nan if pd.isna(x) or x <= min_edad or x > max_edad else x
        )
    return df

def procesar_fechas(df, columna, fecha_inicio=None, fecha_fin=None, generar_derivadas=True):
    """Maneja la columna de fechas, filtra y extrae año/mes/día."""
    if columna in df.columns:
        df[columna] = pd.to_datetime(df[columna], errors="coerce")
        
        if fecha_inicio and fecha_fin:
            df = df[df[columna].between(fecha_inicio, fecha_fin)]
        
        if generar_derivadas:
            df["año"] = df[columna].dt.year
            df["mes"] = df[columna].dt.month
            df["dia"] = df[columna].dt.day
            
    return df