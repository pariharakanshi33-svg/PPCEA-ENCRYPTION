# PPCEA: Priority-based Privacy-preserving Cost-efficient Authentication

A demonstration of priority-based encryption strategies for IoT devices. This project compares strong cryptographic methods (SHA-256) for sensitive data against lightweight methods (XOR) for lower-sensitivity data to optimize energy and time efficiency.

## Overview

In IoT environments, computational resources and energy are limited. PPCEA aims to:
- **Prioritize** data based on sensitivity.
- **Preserve Privacy** using appropriate encryption levels.
- **Cost-efficiency** by reducing overhead for non-critical data.

## Features
- **Cluster A (High Sensitive):** Uses SHA-256 for robust integrity and privacy.
- **Cluster B (Low Sensitive):** Uses a Lightweight XOR approach for efficiency.
- **Performance Metrics:** Benchmarking results for latency comparison.

## Usage
Run the main script to see the performance comparison:
```bash
python3 main.py
```
