# Vehicle Rental System

Microservices-based vehicle rental system built with FastAPI, MySQL, Docker and Consul Service Discovery.

## 🚀 Overview

This project implements a microservices architecture for vehicle rental management, including:

- Vehicle management service
- Rental operations service
- API Gateway
- Service Discovery with Consul
- MySQL database
- Docker containerization using Docker Compose

---

## 🏗️ Architecture

Client  
↓  
API Gateway  
↓  

├── Vehicle Service ──→ MySQL  
│
└── Operations Service
        │
        └── HTTP REST Requests → Vehicle Service
---

## 🛠️ Technologies

- Python 3.11
- FastAPI
- SQLAlchemy
- MySQL
- Docker
- Docker Compose
- Consul
- Requests
- Pydantic

---

## 📦 Microservices

### Vehicle Service

Handles vehicle management operations.

#### Features
- Create vehicle
- Get all vehicles
- Get vehicle by ID
- Filter vehicles
- Update vehicle
- Delete vehicle

#### Port
```txt
8000
```

---

### Operations Service

Handles rental and cancellation processes.

#### Features
- Create rental
- Cancel rental
- Validate availability
- Update vehicle status

#### Port
```txt
8001
```

---

### API Gateway

Central entry point for client requests.

#### Features
- Request routing
- Communication with microservices

#### Port
```txt
8002
```

---

### Consul

Service discovery and registration.

#### Port
```txt
8500
```

---

## 📁 Project Structure

```txt
vehicle-rental-system/
│
├── gateway/
├── vehiculos_microservicio/
├── operaciones_microservicio/
└── docker-compose.yml
```

---

## ▶️ Running the Project

### Clone repository

```bash
git clone <REPOSITORY_URL>
```

### Enter project folder

```bash
cd vehicle-rental-system
```

### Run containers

```bash
docker-compose up --build
```

---

## 🌐 Services Access

| Service | URL |
|---|---|
| Gateway Swagger | http://localhost:8002/docs |
| Vehicles Swagger | http://localhost:8000/docs |
| Operations Swagger | http://localhost:8001/docs |
| Consul | http://localhost:8500 |

---

## 🔌 Main Endpoints

### Vehicles

| Method | Endpoint |
|---|---|
| POST | /vehiculos |
| GET | /vehiculos |
| GET | /vehiculos/{vehiculo_id} |
| GET | /vehiculos/marca/{marca} |
| GET | /vehiculos/modelo/{modelo} |
| GET | /vehiculos/disponible/{disponible} |

---

### Operations

| Method | Endpoint |
|---|---|
| POST | /alquileres |
| PUT | /alquileres/{alquiler_id}/cancelar |

---

## 🔄 Communication Between Services

The Operations Service does not access the database directly.

Instead, it communicates with the Vehicle Service through HTTP REST requests to:

- Validate vehicle availability
- Update vehicle status
- Retrieve vehicle information

This approach centralizes vehicle data management inside the Vehicle Service and improves service separation.

---

## 🐳 Docker Compose

Docker Compose is used to orchestrate all services:

- MySQL
- Vehicle Service
- Operations Service
- API Gateway
- Consul

---

## 👩‍💻 Author

Laura Correa  
Control Engineer | Backend Developer
