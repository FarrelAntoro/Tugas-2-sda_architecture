import json
import time
from notification_service import send_notification

ORDER_COUNT = 10
order_times = []
total_start_time = time.time()

for i in range(ORDER_COUNT):
    order_start_time = time.time()
    order_id = i + 1
    order_data = {"order_id": order_id}

    # Simulate a faster task (saving order to a database) - diubah menjadi 1.5 detik
    print(f"order_processing: Starting save for Order {order_id}...")
    time.sleep(1.5)
    print(f"order_processing: Order {order_id} successfully saved to primary database.") 

    print(f"order_processing: Starting sending message for Order {order_id}.")
    send_notification(order_data)
    print(f"order_processing: Message for order {order_id} successfully sent.")

    order_duration = time.time() - order_start_time
    order_times.append(order_duration)
    print(f"order_processing: Order {order_id} completed in {order_duration:.4f} seconds.\n")

total_running_time = time.time() - total_start_time
average_running_time = sum(order_times) / len(order_times)

print("=" * 50)
print(f"Rata-rata running time per order : {average_running_time:.4f} detik")
print(f"Total running time ({ORDER_COUNT} order)   : {total_running_time:.4f} detik")
print("=" * 50)