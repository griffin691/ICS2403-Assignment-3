import java.util.*;

// Class to model a Node based on the Telecom Network Dataset 
class Node {
    private String name;
    private int latency;
    private double throughput;
    private double packetLoss;
    private List<String> services;

    public Node(String name, int latency, double throughput, double packetLoss, String services) {
        this.name = name;
        this.latency = latency;
        this.throughput = throughput;
        this.packetLoss = packetLoss;
        this.services = Arrays.asList(services.split(", "));
    }

    // Method to model Message-Passing 
    public void sendMessage(Node destination, String message) {
        // Simulating packet loss check 
        if (Math.random() * 100 < this.packetLoss) {
            System.out.println("(!) Packet Drop: Message from " + this.name + " failed to reach " + destination.getName());
        } else {
            // Simulating Latency 
            System.out.println("[Sending] " + this.name + " -> " + destination.getName() + " (Delay: " + this.latency + "ms)");
            destination.receiveMessage(this.name, message);
        }
    }

    public void receiveMessage(String from, String message) {
        System.out.println("[Received] " + this.name + " accepted message from " + from + ": " + message);
    }

    public String getName() { return name; }
}

public class DistributedSystemModel {
    public static void main(String[] args) {
        // Modeling nodes based on the dataset table 
        Node edge1 = new Node("Edge1", 12, 500, 0.2, "RPCCall, Transaction Commit");
        Node core1 = new Node("Core1", 8, 1000, 0.1, "Transaction Commit");
        Node cloud1 = new Node("Cloud1", 20, 1200, 0.3, "RPCCall, Node Failure");

        // Simulating a Transaction Commit event 
        System.out.println("--- Starting Distributed Transaction ---");
        edge1.sendMessage(core1, "INITIATE_COMMIT");
        core1.sendMessage(cloud1, "LOG_TRANSACTION");
    }
}