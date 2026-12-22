import pika
import json
import time

HOST_NAME = 'rabbitmqserver'
QUEUE_NAME = 'order_events'
RABBITMQ_USER = "guest"
RABBITMQ_PASSWORD = "guest"

connection = None

def publish_message(channel, queue_name, message):
    channel.basic_publish(
        exchange='',
        routing_key=queue_name,
        body=message,
        properties=pika.BasicProperties(delivery_mode=2)
    )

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

    ORDER_COUNT = 10
    order_times = []
    total_start_time = time.perf_counter()

    for i in range(ORDER_COUNT):
        order_id = i+1
        order_data = json.dumps({"order_id": (order_id)})
        order_start_time = time.perf_counter()

        # Simulate a faster task (saving order to a database)
        print(f"order_processing: Starting save for Order {order_id}...")
        time.sleep(1.5)
        print(f"order_processing: Order {order_id} successfully saved to database.")

        print(f"order_processing: Starting sending message for Order {order_id}.")
        publish_message(channel, QUEUE_NAME, order_data)
        print(f"order_processing: Event for order {order_id} successfully published.")

        order_duration = time.perf_counter() - order_start_time
        order_times.append(order_duration)
        print(
            f"order_processing: Order {order_id} completed in "
            f"{order_duration:.4f} seconds.\n"
        )

    total_running_time = time.perf_counter() - total_start_time
    average_running_time = sum(order_times) / len(order_times)

    print("=" * 50)
    print(f"Rata-rata running time per order : {average_running_time:.4f} detik")
    print(
        f"Total running time ({ORDER_COUNT} order)   : "
        f"{total_running_time:.4f} detik"
    )
    print("=" * 50)

except pika.exceptions.AMQPConnectionError as e:
    print(f"Connection Error: Could not connect to RabbitMQ on {HOST_NAME}. Please check the server status. Error: {e}")
    
finally:
    if connection is not None and connection.is_open:
        connection.close()
