# ICS 2403: Distributed Systems - Telecom Network Engineering
**Final Year Assignment | TIE JKUAT**

This repository contains the simulation models, architectural designs, and mathematical justifications for the ICS 2403 Distributed Systems assignments.

---

##  Project Structure

As shown in the project workspace, the following files implement the core logic for the assignments:

* **`DistributedSystemModel.java`**: Implements the 3-tier message-passing architecture (Edge -> Core -> Cloud) with simulated latencies.
* **`Load_Balancing.py`**: A Python-based load balancer that dynamically allocates processes based on CPU and memory utilization.
* **`Deadlock_Resolution.java`**: Simulates circular wait detection and implements a rollback strategy via Core2.
* **`Failover_Strategy.py`**: Implements a Primary-Backup heartbeat monitor to ensure high availability during node crashes.

---

##  System Overview

### 1. Architectural Tiers
* **Edge Layer:** Handles real-time `RPCCall` and user-facing transactions.
* **Core Layer:** The reliability backbone managing `Consensus (3PC)` and `Deadlock Resolution`.
* **Cloud Layer:** High-capacity tier for `Large-scale Analytics` and persistent storage.

### 2. Fault Tolerance & Integrity
* **Byzantine Resistance:** Uses quorum-based replication (2/3 nodes) to protect against data corruption in Core1.
* **Failover:** Automated redirection of traffic from failed nodes (Edge1) to healthy backups (Edge2).

---

##  How to Run the Simulations

### Java Execution
```bash
javac DistributedSystemModel.java Deadlock_Resolution.java
java DistributedSystemModel

java Deadlock_Resolution
