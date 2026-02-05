import time

class TelecomNode:
    def __init__(self, name, cpu, memory, latency, services):
        self.name = name
        self.current_cpu = cpu
        self.current_mem = memory
        self.latency = latency
        self.services = services

    def can_handle(self, task_cpu, task_mem):
        # Ensure node does not exceed 90% utilization for stability
        if (self.current_cpu + task_cpu <= 90) and (self.current_mem + task_mem <= 16):
            return True
        return False

# 1. Initialize nodes using the Assignment 2 Dataset 
network_nodes = [
    TelecomNode("EdgeA", 40, 4, 10, ["RPCCall", "DataReplication"]),
    TelecomNode("EdgeB", 48, 5, 14, ["RPCCall", "Migration"]),
    TelecomNode("CoreX", 65, 8, 7, ["TransactionCommit"]),
    TelecomNode("CoreY", 58, 7, 9, ["Recovery", "Load Balancing"]),
    TelecomNode("CloudZ", 72, 16, 22, ["Analytics", "RPCCall"])
]

def load_balancer(task_name, task_cpu, task_mem, requires_low_latency=False):
    print(f"\n[INCOMING TASK] {task_name} (Req: {task_cpu}% CPU, {task_mem}GB RAM)")
    
    # 2. Filter nodes by Latency requirement 
    # If a task is real-time, we avoid CloudZ (Max Latency: 22ms)
    candidate_nodes = network_nodes
    if requires_low_latency:
        candidate_nodes = [n for n in network_nodes if n.latency < 15]
        print(f" > Optimization: Routing to low-latency tiers only.")

    # 3. Sort by current CPU to balance the load 
    candidate_nodes.sort(key=lambda x: x.current_cpu)

    for node in candidate_nodes:
        if node.can_handle(task_cpu, task_mem):
            print(f" [SUCCESS] Allocated to {node.name} (New CPU: {node.current_cpu + task_cpu}%)")
            node.current_cpu += task_cpu
            node.current_mem += task_mem
            return True
            
    print(f" [FAILED] Resource exhaustion. Task {task_name} rejected.")
    return False

# --- Simulation of Process Allocation ---
# Task A: Real-time Data Replication 
load_balancer("DataReplication_Handoff", 15, 1, requires_low_latency=True)

# Task B: Heavy Analytics (High resource req) 
load_balancer("Core_Network_Analytics", 25, 4)

# Task C: Cloud Migration Service 
load_balancer("Service_Migration", 10, 2)