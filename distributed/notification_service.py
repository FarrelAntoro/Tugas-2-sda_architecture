import pika
import json
import time

HOST_NAME = 'rabbitmqserver'
QUEUE_NAME = 'order_events'

try:
    connection = pika.BlockingConnection(pika.ConnectionParameters(host=HOST_NAME))
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)
    
    print(f"notification_service: Start checking queue '{QUEUE_NAME}' for messages.")

    messages_processed = 0

    while True:
        method_frame, header_frame, body = channel.basic_get(QUEUE_NAME, auto_ack=False)

        if method_frame:
            order_info = json.loads(body)
            print(f"notification_service: Received event with order id {order_info['order_id']}. Simulating task...")
            
            # Simulate a slower task (sending an email)
            time.sleep(3)
            
            print(f"notification_service: Task for order id {order_info['order_id']} finished.")
            
            channel.basic_ack(delivery_tag=method_frame.delivery_tag)
            messages_processed += 1
            
        else:
            print(f"notification_service: Queue is empty. Processed {messages_processed} messages. Shutting down notification_service.")
            break
    
    # input('Press any key')

except pika.exceptions.AMQPConnectionError as e:
    print(f"Connection Error: Could not connect to RabbitMQ on {HOST_NAME}. Please check the server status. Error: {e}")
    
finally:
    if connection.is_open:
        connection.close()