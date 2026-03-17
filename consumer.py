import pika
import os
import time
import sys

def callback(ch, method, properties, body):
    print(f" [x] Received {body.decode()}", flush=True)
    # Simulate processing time
    time.sleep(1)
    print(f" [x] Done processing {body.decode()}", flush=True)
    ch.basic_ack(delivery_tag=method.delivery_tag)

def main():
    rabbitmq_host = os.environ.get('RABBITMQ_HOST', 'rabbitmq')
    rabbitmq_user = os.environ.get('RABBITMQ_USER', 'guest')
    rabbitmq_pass = os.environ.get('RABBITMQ_PASS', 'guest')

    credentials = pika.PlainCredentials(rabbitmq_user, rabbitmq_pass)
    parameters = pika.ConnectionParameters(host=rabbitmq_host, credentials=credentials)
    
    connection = None
    while not connection:
        try:
            print(f"Connecting to RabbitMQ at {rabbitmq_host}...", flush=True)
            connection = pika.BlockingConnection(parameters)
        except pika.exceptions.AMQPConnectionError:
            print("Connection failed, retrying in 5 seconds...", flush=True)
            time.sleep(5)

    channel = connection.channel()

    channel.queue_declare(queue='message_queue', durable=True)
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue='message_queue', on_message_callback=callback)

    print(' [*] Waiting for messages. To exit press CTRL+C', flush=True)
    channel.start_consuming()

if __name__ == '__main__':
    main()
