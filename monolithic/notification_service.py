import time

def send_notification(order_info):
    print(f"notification_service: Starting email task for Order {order_info['order_id']}...")
    
    # Simulate a slower task (sending an email)
    time.sleep(4)

    print(f"notification_service: Task for order id {order_info['order_id']} finished.")
