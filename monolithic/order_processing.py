import json
import time
from notification_service import send_notification

ORDER_COUNT = 3
for i in range(ORDER_COUNT):
    order_id = i+1
    order_data = {"order_id": (order_id)}

    # Simulate a faster task (saving order to a database)
    print(f"order_processing: Starting save for Order {order_id}...")
    time.sleep(1)
    print(f"order_processing: Order {order_id} successfully saved to primary database.") 

    print(f"order_processing: Starting sending message for Order {order_id}.")
    send_notification(order_data)
    print(f"order_processing: Message for order {order_id} successfully sent.")
