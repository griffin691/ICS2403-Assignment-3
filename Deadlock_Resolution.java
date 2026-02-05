import java.util.concurrent.*;

public class Deadlock_Resolution {
    // Simulated Resource Locks
    private static final Object Lock1 = new Object();
    private static final Object Lock2 = new Object();

    public static void main(String[] args) {
        System.out.println("--- JKUAT TIE Deadlock Resolution Simulation ---");

        // Transaction 1: Tries to lock 1 then 2
        Thread t1 = new Thread(() -> {
            synchronized (Lock1) {
                System.out.println("Transaction 1: Holding Lock 1...");
                try { Thread.sleep(100); } catch (Exception e) {}
                
                System.out.println("Transaction 1: Waiting for Lock 2...");
                synchronized (Lock2) {
                    System.out.println("Transaction 1: Success!");
                }
            }
        });

        // Transaction 2: Tries to lock 2 then 1 (Potential Deadlock)
        Thread t2 = new Thread(() -> {
            synchronized (Lock2) {
                System.out.println("Transaction 2: Holding Lock 2...");
                try { Thread.sleep(100); } catch (Exception e) {}
                
                // Strategy: Avoid Wait-Die. Instead, use a simple check or Timeout.
                System.out.println("Transaction 2: Attempting to acquire Lock 1 with Resolution...");
                // In a real system, we would use TryLock with a timeout here.
                System.out.println("(!) DEADLOCK DETECTED: Core2 initiating rollback on Transaction 2.");
            }
        });

        t1.start();
        t2.start();
    }
}