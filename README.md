RabbitMQ Server:
```
docker run -d --name rabbitmq -p 5672:5672 -p 15672:15672 rabbitmq:3-management
```

- docker run -d: Runs a Docker container as a background process.
- name rabbitmq: Assigns the name rabbitmq to the container.
- -p 5672:5672: Maps the standard AMQP port.
- -p 15672:15672: Maps the Management Plugin port.
- rabbitmq:3-management: Specifies the Docker image to use.

Python virtual environment (optional):
```
python -m venv venv
```

Installations:
```
pip install pika
```


C14250020 Was here
