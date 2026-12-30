### **Study Guide: Operating Systems (Lecture 3)**

*   **Processes vs. Threads**
    *   **Process:** An independent program in execution, possessing its own memory space and system resources.
    *   **Thread:** The smallest unit of execution within a process; multiple threads share the same process memory and resources for efficient communication.

*   **Deadlock Conditions** (All four must be present simultaneously for a deadlock to occur):
    *   **Mutual Exclusion:** At least one resource must be held in a non-shareable mode.
    *   **Hold and Wait:** A process must be holding at least one resource and waiting to acquire additional resources currently held by other processes.
    *   **No Preemption:** Resources cannot be forcibly taken from a process; they can only be released voluntarily.
    *   **Circular Wait:** A closed chain of processes exists, where each process holds one or more resources needed by the next process in the chain.

*   **CPU Scheduling Algorithms**
    *   **First-Come, First-Served (FCFS):** Processes are executed in the exact order they arrive (non-preemptive; prone to the "convoy effect").
    *   **Shortest Job First (SJF):** The process with the smallest total execution time is scheduled next (minimizes average waiting time).
    *   **Round Robin (RR):** Each process is assigned a fixed time slice (quantum) in a cyclic order, ensuring fair CPU distribution (preemptive).

---

### **Quick Review Questions**
1. What is the primary difference in resource sharing between a process and a thread?
2. Name all four necessary conditions for a system deadlock to occur.
3. Which CPU scheduling algorithm assigns a fixed time quantum to each process in a cyclic order?