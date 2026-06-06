# Backend Memory Leak Detection & Optimization

## Project Overview

This project focuses on detecting, monitoring, and optimizing backend memory usage in long-running systems. The system simulates memory leaks, monitors memory consumption in real time, performs automatic cleanup workflows, and validates backend stability using stress testing.

The project was developed using FastAPI and Python as part of a backend performance optimization internship task.

---

# Objectives

* Detect backend memory leaks
* Monitor memory usage continuously
* Simulate long-running session behavior
* Implement automatic cleanup workflows
* Optimize memory utilization
* Prevent backend crashes under load
* Generate performance monitoring logs

---

# Tech Stack

## Backend

* FastAPI
* Python

## Monitoring & Optimization

* psutil
* memory-profiler
* gc (Garbage Collector)

## Stress Testing

* Locust
---
```
# Project Structure

backend-memory-optimization/

├── app/
│   ├── cleanup/
│   ├── monitoring/
│   ├── routes/
│   └── main.py
│
├── logs/
│   └── memory.log
│
├── locustfile.py
├── requirements.txt
└── README.md
```
---

# Features

## Real-Time Memory Monitoring

* Tracks RSS memory
* Tracks VMS memory
* CPU usage monitoring
* Automatic memory logging

## Memory Leak Simulation

* Simulates memory retention using global objects
* Creates controlled memory growth for testing

## Cleanup Workflow

* Threshold-based cleanup mechanism
* Automatic garbage collection
* Memory stabilization

## Stress Testing

* Concurrent user simulation
* Long-running session testing
* Backend performance validation

---

# API Endpoints

## Home Endpoint

GET /

Response:
{
"message": "Memory Optimization Backend Running"
}

---

## Leak Simulation Endpoint

GET /simulate-leak

Purpose:
Simulates backend memory leaks by storing large objects in memory.

---

# Running the Project

## Create Virtual Environment

python -m venv venv

---

## Activate Environment

### Windows

venv\Scripts\activate

---

## Install Dependencies

pip install -r requirements.txt

---

## Run FastAPI Server

uvicorn app.main:app --reload

---

# Stress Testing

Run Locust:

locust

Open:
http://localhost:8089

Use:

* Users: 20
* Spawn Rate: 2

---

# Monitoring Workflow

1. Memory usage is tracked every 10 seconds
2. Logs are stored inside logs/memory.log
3. Cleanup triggers automatically when threshold exceeds limit
4. Garbage collection releases unused memory

---

# Optimization Strategy

The system uses:

* Automatic cleanup workflows
* Threshold-based monitoring
* Garbage collection optimization
* Long-running session testing

This prevents uncontrolled backend memory growth.

---

# Test Results

## Load Test

* Concurrent Users: 20
* Total Requests: 846+
* Failure Rate: 0%

## Performance

* Stable memory behavior observed
* Automatic cleanup successful
* No backend crashes during testing

---

# Conclusion

The project successfully demonstrates:

* Memory leak detection
* Real-time monitoring
* Backend optimization
* Cleanup automation
* Long-running session stability

The backend remained stable under sustained load and memory pressure conditions.
