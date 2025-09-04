# **Proyecto para Unir Archivos PDF**

Este script de Python permite unir múltiples archivos PDF, ordenados numéricamente, en un único archivo llamado join.pdf. El proyecto utiliza Pipenv para gestionar las dependencias y el entorno virtual.

## **Requisitos Previos**

Antes de comenzar, asegúrate de tener instalados los siguientes programas en tu sistema:

1. **Python 3.8 o superior**: [Página oficial de Python](https://www.python.org/downloads/)  
2. **Pipenv**: Si no lo tienes, puedes instalarlo con pip (el gestor de paquetes de Python):  
   pip install \--user pipenv

## **⚙️ Instalación para Desarrolladores**

Sigue estos pasos si has clonado el repositorio y necesitas configurar el entorno de desarrollo:

1. **Clona el repositorio** (si aún no lo has hecho):  
   git clone \<URL\_DEL\_REPOSITORIO\_PRIVADO\>  
   cd \<NOMBRE\_DEL\_REPOSITORIO\>

2. **Instala las dependencias**: Dentro de la carpeta del proyecto, ejecuta el siguiente comando. Pipenv creará un entorno virtual y descargará las librerías especificadas en el Pipfile (en este caso, PyPDF2).  
   pipenv install

3. **Activa el entorno virtual**: Para poder ejecutar el script con las dependencias instaladas, debes activar el shell del entorno virtual.  
   pipenv shell

   Una vez activado, verás el nombre del entorno virtual al inicio de la línea de tu terminal.

## **🚀 Uso del Script**

1. **Agrega tus archivos**: Coloca todos los archivos PDF que deseas unir dentro de la carpeta /pdf.  
   * **Importante**: Asegúrate de que los nombres de los archivos comiencen con un número para garantizar el orden correcto. El script ordenará los archivos basándose en ese número inicial.  
   * Ejemplos de nombres válidos: 1-acta.pdf, 2\_contrato.pdf, 3-documento.pdf, 10 resumen.pdf.  
2. **Ejecuta el script**: Con el entorno virtual activado (pipenv shell), ejecuta el script principal desde la raíz del proyecto:  
   python merge\_pdfs.py

3. **Encuentra el resultado**: Al finalizar la ejecución, se creará un nuevo archivo llamado join.pdf en la carpeta raíz del proyecto. Este archivo contiene todos los PDF de la carpeta /pdf unidos en el orden correcto.

¡Y eso es todo\! Ya tienes tu entorno configurado y listo para usar.