import time
import requests

latencies = []
start_time = time.time()

while time.time() - start_time < 10:  # run for 10 seconds
    t1 = time.time()
    try:
        requests.get("http://localhost:8080")
        t2 = time.time()
        latencies.append((t2 - t1) * 1000)  # convert to ms
    except Exception as e:
        latencies.append(None)
    
    time.sleep(0.2)  # 200ms interval

# Print latency table
print("Measurement | Latency (ms)")
print("---------------------------")
for i, l in enumerate(latencies):
    print(f"{i+1:11d} | {l:.3f}")

# Print summary
print("\nAverage latency:", sum(latencies)/len(latencies))
print("Min latency:", min(latencies))
print("Max latency:", max(latencies))
