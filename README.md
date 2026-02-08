# 🚚 Smart Route Optimizer using Dijkstra’s Algorithm

This project implements a smart route optimization system for delivery logistics using **Dijkstra’s shortest path algorithm**. It efficiently determines the optimal delivery route from a central hub to customers while managing delivery requests using a queue-based approach.

---

## 📌 Project Overview

Efficient route planning is crucial in logistics and delivery systems. This project simulates a delivery network and calculates the shortest and most optimal path from a **Hub** to a **Customer**, ensuring minimum travel cost.

Key features include:
- Graph-based route modeling
- Shortest path calculation using Dijkstra’s algorithm
- Delivery request handling using a queue (FIFO)

---

## 🧠 Core Concepts Used

- Graph representation (Adjacency list)
- Dijkstra’s Algorithm
- Priority Queue (`heapq`)
- Queue data structure (`deque`)

---

## 🗺️ Graph Structure

The delivery network consists of:
- **Hub** (starting point)
- Intermediate nodes (A, B, C, D)
- **Customer** (destination)

Each edge has a weight representing distance or cost.

---

## ⚙️ Algorithm Details

### 1. Dijkstra’s Algorithm
- Computes the shortest distance from the hub to all nodes
- Uses a priority queue for efficiency

### 2. Path Reconstruction
- Tracks previous nodes to reconstruct the optimal path

### 3. Delivery Queue
- Manages delivery destinations using a FIFO queue
- Processes deliveries one by one

---

## 📈 Sample Output

