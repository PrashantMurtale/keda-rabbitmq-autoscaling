# KEDA RabbitMQ Autoscaling

This project demonstrates how to use KEDA (Kubernetes Event-driven Autoscaling) to scale a Kubernetes deployment based on the length of a RabbitMQ queue.

## Components
*   `consumer.py`: A Python application that reads messages from a RabbitMQ queue and processes them.
*   `producer.py`: A script to publish messages to the RabbitMQ queue.
*   K8s Manifests: Deploy RabbitMQ, the consumer application, and the KEDA `ScaledObject`.

## Prerequisites
1.  A Kubernetes cluster (e.g., Minikube, kind, or managed K8s like AKS/EKS/GKE).
2.  [KEDA installed](https://keda.sh/docs/latest/deploy/) in your cluster.
3.  `kubectl` and `docker` cli installed locally.

## Setup Instructions

1.  **Build the Consumer Image**
    If you are using Minikube or Kind, you need to load the image into the cluster.
    ```bash
    # For minikube:
    eval $(minikube docker-env)
    docker build -t rabbitmq-consumer:latest .
    
    # For kind:
    docker build -t rabbitmq-consumer:latest .
    kind load docker-image rabbitmq-consumer:latest
    ```

2.  **Deploy RabbitMQ**
    ```bash
    kubectl apply -f rabbitmq.yaml
    ```
    Wait for the rabbitmq pod to be ready:
    ```bash
    kubectl get pods -w
    ```

3.  **Deploy the Consumer**
    ```bash
    kubectl apply -f consumer-deployment.yaml
    ```

4.  **Deploy the KEDA ScaledObject**
    ```bash
    kubectl apply -f scaledobject.yaml
    ```

## Testing Autoscaling

1.  Open two terminal windows.
2.  In terminal 1, watch the pods dynamically scale:
    ```bash
    kubectl get pods -w
    ```
3.  In terminal 2, port-forward RabbitMQ to run the producer locally:
    ```bash
    kubectl port-forward svc/rabbitmq 5672:5672
    ```
4.  In a third terminal window (or stop the port-forward temporarily), run the producer script:
    ```bash
    pip install -r requirements.txt
    python producer.py
    ```
    This publishes 50 messages to the queue. Watch terminal 1 to see KEDA scale up the consumer deployment!
