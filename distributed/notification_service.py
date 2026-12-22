import pika
import json
import time

HOST_NAME = 'rabbitmqserver'
QUEUE_NAME = 'order_events'
RABBITMQ_USER = "guest"
RABBITMQ_PASSWORD = "guest"
connection = None

try:
    credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASSWORD)
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host=HOST_NAME,
            port=5672,
            credentials=credentials
        )
    )
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)
    
    print(f"notification_service: Start checking queue '{QUEUE_NAME}' for messages.")

    messages_processed = 0
    idle_timeout = 5
    last_message_time = None

    while True:
        method_frame, header_frame, body = channel.basic_get(QUEUE_NAME, auto_ack=False)

        if method_frame:
            order_info = json.loads(body)
            print(f"notification_service: Received event with order id {order_info['order_id']}. Simulating task...")

            # Simulate a slower task (sending an email)
            time.sleep(4)

            print(f"notification_service: Task for order id {order_info['order_id']} finished.")

            channel.basic_ack(delivery_tag=method_frame.delivery_tag)
            messages_processed += 1
            last_message_time = time.monotonic()

        else:
            # Wait for the first message.
            if messages_processed > 0 and last_message_time is not None:
                idle_time = time.monotonic() - last_message_time

                if idle_time >= idle_timeout:
                    print(
                        f"notification_service: Queue is empty. "
                        f"Processed {messages_processed} messages. "
                        f"Shutting down notification_service."
                    )
                    break

    # input('Press any key')
except pika.exceptions.AMQPConnectionError as e:
    print(f"Connection Error: Could not connect to RabbitMQ on {HOST_NAME}. Please check the server status. Error: {e}")
    
finally:
    if connection is not None and connection.is_open:
        connection.close()