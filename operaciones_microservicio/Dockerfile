# 1. Imagen base de Python
FROM python:3.11

# 2. Directorio de trabajo dentro del contenedor
WORKDIR /app

# 3. Copiar requirements
COPY requirements.txt .

# 4. Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copiar todo el proyecto
COPY . .

# 6. Exponer puerto de FastAPI
EXPOSE 8000

# 7. Comando para ejecutar la app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]