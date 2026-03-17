import pika
import sys
import os

def main():
    rabbitmq_host = os.environ.get('RABBITMQ_HOST', 'localhost')
    rabbitmq_user = os.environ.get('RABBITMQ_USER', 'guest')
    rabbitmq_pass = os.environ.get('RABBITMQ_PASS', 'guest')
    messages_count = int(os.environ.get('MESSAGE_COUNT', '50'))

    credentials = pika.PlainCredentials(rabbitmq_user, rabbitmq_pass)
    parameters = pika.ConnectionParameters(host=rabbitmq_host, credentials=credentials)
    
    try:
        connection = pika.BlockingConnection(parameters)
        channel = connection.channel()
        channel.queue_declare(queue='message_queue', durable=True)

        print(f"Publishing {messages_count} messages to message_queue...")
        for i in range(messages_count):
            message = f"Task {i}"
            channel.basic_publish(
                exchange='',
                routing_key='message_queue',
                body=message,
                properties=pika.BasicProperties(
                    delivery_mode=2,  # make message persistent
                ))
            print(f" [x] Sent {message}")

        connection.close()
    except Exception as e:
        print(f"Failed to connect and send messages: {e}")

if __name__ == '__main__':
    main()
