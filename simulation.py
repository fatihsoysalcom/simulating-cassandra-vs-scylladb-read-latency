import time
import random

class StorageNode:
    """Simulates a storage node with garbage collection pauses (Cassandra style) vs async C++ engine (ScyllaDB style)."""
    def __init__(self, name, is_cpp_engine=False):
        self.name = name
        self.is_cpp_engine = is_cpp_engine

    def read_data(self):
        start = time.perf_counter()
        
        if not self.is_cpp_engine:
            # Simulate Java JVM Garbage Collection pause occasionally
            if random.random() < 0.15:
                time.sleep(random.uniform(0.015, 0.040))
        
        # Standard I/O latency with network jitter
        base_latency = random.uniform(0.001, 0.004)
        time.sleep(base_latency)
        
        return (time.perf_counter() - start) * 1000 # Return in ms

def run_benchmark(node, iterations=100):
    latencies = [node.read_data() for _ in range(iterations)]
    latencies.sort()
    p99 = latencies[int(iterations * 0.99)]
    avg = sum(latencies) / len(latencies)
    return avg, p99

if __name__ == "__main__":
    print("--- Discord Migration Simulation: Cassandra vs ScyllaDB ---\n")
    
    # Cassandra simulation (JVM-based, higher tail latency due to GC)
    cassandra = StorageNode("Apache Cassandra (Java/JVM)", is_cpp_engine=False)
    
    # ScyllaDB simulation (C++ seastar framework, thread-per-core, predictable latency)
    scylladb = StorageNode("ScyllaDB (C++/Seastar)", is_cpp_engine=True)
    
    cass_avg, cass_p99 = run_benchmark(cassandra)
    scyl_avg, scyl_p99 = run_benchmark(scylladb)
    
    print(f"{cassandra.name}:")
    print(f"  Average Latency: {cass_avg:.2f} ms")
    print(f"  P99 Tail Latency: {cass_p99:.2f} ms (affected by GC pauses)\n")
    
    print(f"{scylladb.name}:")
    print(f"  Average Latency: {scyl_avg:.2f} ms")
    print(f"  P99 Tail Latency: {scyl_p99:.2f} ms (consistent async execution)\n")
    
    improvement = ((cass_p99 - scyl_p99) / cass_p99) * 100
    print(f"P99 Tail Latency Improvement with ScyllaDB: {improvement:.1f}%")
