# **Proyecto para Unir Archivos PDF**

Este script de Python permite unir múltiples archivos PDF, ordenados numéricamente, en un único archivo llamado join.pdf. El proyecto utiliza Pipenv para gestionar las dependencias y el entorno virtual.

## **Requisitos Previos**

Antes de comenzar, asegúrate de tener instalados los siguientes programas en tu sistema:

1. **Python 3.8 o superior**: [Página oficial de Python](https://www.python.org/downloads/)  
2. **Pipenv**: Si no lo tienes, puedes instalarlo con pip (el gestor de paquetes de Python):  
   pip install \--user pipenv

## **⚙️ Instalación**

Sigue estos pasos si has clonado el repositorio y necesitas configurar el entorno de desarrollo:

1. **Instala las dependencias**: Dentro de la carpeta del proyecto, ejecuta el siguiente comando. Pipenv creará un entorno virtual y descargará las librerías especificadas en el Pipfile (en este caso, PyPDF2)

```bash
   pipenv install
```
3. **Activa el entorno virtual**: Para poder ejecutar el script con las dependencias instaladas, debes activar el shell del entorno virtual.
```bash  
   pipenv shell
```
## **🚀 Uso del Script**

**Agrega tus archivos**: Coloca todos los archivos PDF que deseas unir dentro de la carpeta /pdf.  
   * **Importante**: Asegúrate de que los nombres de los archivos comiencen con un número para garantizar el orden correcto. El script ordenará los archivos basándose en ese número inicial.  
   * Ejemplos de nombres válidos: 1-acta.pdf, 2\_contrato.pdf, 3-documento.pdf, 10 resumen.pdf.
  