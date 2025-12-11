# 📚 Gestor de Biblioteca Personal: Migración a KeyDB (Redis-Py)

Este proyecto es la **cuarta refactorización** de la aplicación, migrando de la base de datos de documentos MongoDB al almacén de claves-valor en memoria **KeyDB** (compatible con Redis).

Esta arquitectura se enfoca en el **alto rendimiento**. Cada libro se almacena como un documento JSON serializado. Se utiliza un patrón de **indexación de Sets** para facilitar las búsquedas por Autor y Género.

## 🎯 Requisitos Funcionales

La aplicación mantiene todas las funcionalidades principales, ahora operando con KeyDB.

## 🛠️ Prerrequisitos

1.  **Python 3.x**
2.  **KeyDB Server** (o Redis Server) en ejecución.
3.  **Variables de Entorno** configuradas en un archivo `.env`.

## 🗄️ Configuración de KeyDB

### A. Instalación de Dependencias

Asegúrate de que tu archivo `requirements.txt` contenga `redis` y `python-dotenv`:

pip install -r requirements.txt

### B. Servidor KeyDB
Debes instalar y ejecutar el servidor KeyDB (o Redis) en tu entorno de desarrollo. Por defecto, KeyDB se ejecuta en localhost:6379.

### C. Configuración del Archivo .env
Crea un archivo llamado .env en la raíz del proyecto para definir las credenciales de conexión:

# Archivo .env
KEYDB_HOST=localhost
KEYDB_PORT=6379

### 🚀 Instrucciones de Ejecución
Abre la terminal en la carpeta del proyecto.

Asegúrate de que tu servidor KeyDB esté activo.

Ejecuta el archivo principal:

python main.py

Al iniciarse, el programa intentará conectarse a KeyDB usando las variables definidas en el archivo .env. Si tiene éxito, mostrará el menú para comenzar a gestionar tus libros.

