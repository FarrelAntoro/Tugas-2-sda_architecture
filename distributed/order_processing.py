import pika
import json
import time

HOST_NAME = 'rabbitmqserver'
QUEUE_NAME = 'order_events'

def publish_message(channel, queue_name, message):
    channel.basic_publish(
        exchange='',
        routing_key=queue_name,
        body=message,
        properties=pika.BasicProperties(delivery_mode=2)
    )

try:
    connection = pika.BlockingConnection(pika.ConnectionParameters(host=HOST_NAME))
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)
        
    ORDER_COUNT = 3
    for i in range(ORDER_COUNT):
        order_id = i+1
        order_data = json.dumps({"order_id": (order_id)})

        # Simulate a faster task (saving order to a database)
        print(f"order_processing: Starting save for Order {order_id}...")
        time.sleep(1)
        print(f"order_processing: Order {order_id} successfully saved to database.")

        print(f"order_processing: Starting sending message for Order {order_id}.")
        publish_message(channel, QUEUE_NAME, order_data)
        print(f"order_processing: Event for order {order_id} successfully published.")

    # input('Press any key')

except pika.exceptions.AMQPConnectionError as e:
    print(f"Connection Error: Could not connect to RabbitMQ on {HOST_NAME}. Please check the server status. Error: {e}")
    
finally:
    if connection.is_open:
        connection.close()
