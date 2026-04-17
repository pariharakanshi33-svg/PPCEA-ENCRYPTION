import time
from encryption_engine import EncryptionEngine

def print_header(title):
    print("\n" + "="*50)
    print(f" {title.center(48)} ")
    print("="*50)

def main():
    # Sample IoT Data Clusters
    clusters = {
        "High Sensitive (Cluster A)": {
            "heart_rate": 95,
            "ecg": "Normal rhythm",
            "blood_pressure": "120/80"
        },
        "Low Sensitive (Cluster B)": {
            "temperature": 37.2,
            "steps": 4500,
            "humidity": 45
        }
    }

    print_header("PPCEA: Priority-based IoT Authentication Demo")
    
    performance_metrics = {}

    for name, data in clusters.items():
        is_high = "High" in name
        priority_label = "HIGH" if is_high else "LOW"
        
        print(f"\n[+] Processing {name}...")
        print(f"    Raw Data: {data}")

        start_time = time.time()
        
        # Determine encryption strategy
        if is_high:
            encrypted = EncryptionEngine.priority_encrypt("High", data)
        else:
            encrypted = EncryptionEngine.priority_encrypt("Low", data)
            
        end_time = time.time()
        duration = end_time - start_time
        performance_metrics[priority_label] = duration

        print(f"    Encrypted Result: {encrypted}")
        print(f"    Latency: {duration:.8f} seconds")

    print_header("Performance Comparison")
    
    high_time = performance_metrics["HIGH"]
    low_time = performance_metrics["LOW"]
    
    print(f"Strong Encryption (High Priority): {high_time:.8f}s")
    print(f"Lightweight Encryption (Low Priority): {low_time:.8f}s")
    
    if low_time > 0:
        improvement = high_time / low_time
        print(f"\nEfficiency Gain: {improvement:.1f}x faster for Low Sensitive data")
    
    print("\n[!] Demonstration Complete. Optimized for IoT resource constraints.")

if __name__ == "__main__":
    main()
