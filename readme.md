Sistema de Alquiler de Vehículos con Microservicios
Descripción

Este proyecto implementa una arquitectura de microservicios para la gestión de alquiler de vehículos utilizando FastAPI, Docker y Consul.

La solución está compuesta por:

Microservicio de vehículos
Microservicio de operaciones/alquileres
API Gateway
Service Discovery con Consul
Base de datos MySQL
Contenedores Docker orquestados con Docker Compose
Arquitectura
Cliente
   ↓
Gateway
   ↓
┌───────────────────────┐
│                       │
↓                       ↓
Vehículos         Operaciones
                         ↓
                   Vehículos
                         ↓
                      MySQL
Tecnologías utilizadas
Python 3.11
FastAPI
SQLAlchemy
MySQL
Docker
Docker Compose
Consul
Requests
Pydantic


Microservicios
1. Vehículos

Gestiona toda la información relacionada con vehículos.

Funcionalidades
Crear vehículo
Obtener vehículos
Obtener vehículo por ID
Filtrar vehículos
Actualizar vehículo
Eliminar vehículo
Puerto
8000


2. Alquileres u Operaciones

Gestiona alquileres y cancelaciones.

Funcionalidades
Crear alquiler
Cancelar alquiler
Validar disponibilidad
Cambiar estado del vehículo
Puerto
8001

3. Gateway

Punto único de entrada para el cliente.

Funcionalidades
Redireccionar peticiones
Comunicación entre microservicios
Puerto
8002

4. Consul

Service Discovery para registro de microservicios.

Puerto
8500

Estructura del proyecto
renta_vehiculos/
│
├── vehiculos_microservicio/
│
├── operaciones_microservicio/
│
├── gateway/
│
└── docker-compose.yml

Ejecución del proyecto
1. Clonar repositorio
git clone <URL_DEL_REPOSITORIO>
2. Entrar al proyecto
cd renta_vehiculos
3. Levantar contenedores
docker-compose up --build
Acceso a servicios
Servicio	URL
Gateway Swagger	http://localhost:8002/docs
Vehículos Swagger	http://localhost:8000/docs
Operaciones Swagger	http://localhost:8001/docs
Consul	http://localhost:8500
Endpoints principales
Vehículos
Crear vehículo
POST /vehiculos
Obtener vehículos
GET /vehiculos
Obtener vehículo por ID
GET /vehiculos/{vehiculo_id}
Obtener por marca
GET /vehiculos/marca/{marca}
Obtener por modelo
GET /vehiculos/modelo/{modelo}
Obtener por disponibilidad
GET /vehiculos/disponible/{disponible}
Operaciones
Crear alquiler
POST /alquileres
Cancelar alquiler
PUT /alquileres/{alquiler_id}/cancelar
Comunicación entre servicios

El microservicio de operaciones se comunica con el microservicio de vehículos mediante HTTP REST utilizando la librería Requests.

Ejemplo:

Operaciones → Vehículos
Docker Compose

El proyecto utiliza Docker Compose para ejecutar todos los servicios de forma centralizada:

MySQL
Vehículos
Operaciones
Gateway
Consul
Autor

Laura Correa

Ingeniera de Control | Backend Developer 