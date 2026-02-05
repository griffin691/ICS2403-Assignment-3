import time

class TelecomSystem:
    def __init__(self, primary_node, backup_node):
        self.primary = primary_node
        self.backup = backup_node
        self.is_primary_alive = True

    def monitor_heartbeat(self):
        # Simulating a check on node health
        if not self.is_primary_alive:
            print(f"(!) ALERT: {self.primary} has CRASHED.")
            self.initiate_failover()
        else:
            print(f"[STATUS] {self.primary} is healthy. Heartbeat active.")

    def initiate_failover(self):
        print(f"[FAILOVER] Redirecting all traffic to {self.backup}...")
        print(f"[SUCCESS] System restored. {self.backup} is now the ACTIVE node.")

# --- Simulation ---
# Using Edge1 (Primary) and Edge2 (Backup) from the dataset
system = TelecomSystem("Edge1", "Edge2")

# Normal Operation
system.monitor_heartbeat()

# Simulate a failure
time.sleep(1)
system.is_primary_alive = False
system.monitor_heartbeat()