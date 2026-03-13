from solace.messaging.resources.topic import Topic
from solace.messaging.resources.queue import Queue
import time

class Publisher:

    def __init__(self, messaging_service, logger):
        self.service = messaging_service
        self.logger = logger

    def publish(self, topic_name=None, queue_name=None, payload="Test message", count=1, interval=0.0):
        if queue_name:
            self._publish_persistent_to_queue(queue_name, payload, count, interval)
        elif topic_name:
            self._publish_direct_to_topic(topic_name, payload, count, interval)
        else:
            self.logger.error("No topic or queue provided for publishing.")

    def _publish_direct_to_topic(self, topic_name, payload, count, interval):
        topic = Topic.of(topic_name)
        publisher = self.service.create_direct_message_publisher_builder().build()
        publisher.start()
        self.logger.info(f"Started direct publisher for topic: '{topic_name}'")

        for i in range(count):
            msg = f"{payload} [{i+1}/{count}]" if count > 1 else payload
            message = self.service.message_builder().build(msg)
            publisher.publish(message, topic)
            self.logger.info(f"Published: {msg}")
            
            if i < count - 1 and interval > 0:
                time.sleep(interval)
                
        time.sleep(0.5)
        publisher.terminate()

    def _publish_persistent_to_queue(self, queue_name, payload, count, interval):
        queue = Queue.durable_exclusive_queue(queue_name)
        publisher = self.service.create_persistent_message_publisher_builder().build()
        publisher.start()
        self.logger.info(f"Started persistent publisher for queue: '{queue_name}'")

        for i in range(count):
            msg = f"{payload} [{i+1}/{count}]" if count > 1 else payload
            message = self.service.message_builder().build(msg)
            publisher.publish(message, queue)
            self.logger.info(f"Published: {msg}")
            
            if i < count - 1 and interval > 0:
                time.sleep(interval)

        time.sleep(0.5)
        publisher.terminate()