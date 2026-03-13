from solace.messaging.resources.topic_subscription import TopicSubscription
from solace.messaging.resources.queue import Queue
import time

class Subscriber:

    def __init__(self, messaging_service, logger):
        self.service = messaging_service
        self.logger = logger

    def subscribe(self, topic_name=None, queue_name=None):
        if queue_name:
            self._subscribe_queue(queue_name)
        elif topic_name:
            self._subscribe_topic(topic_name)
        else:
            self.logger.error("No topic or queue provided for subscribing.")

    def _subscribe_topic(self, topic_name):
        topic_sub = TopicSubscription.of(topic_name)
        receiver = self.service.create_direct_message_receiver_builder()\
            .with_subscriptions([topic_sub])\
            .build()
        
        receiver.start()
        
        self.logger.info(f"Subscribed (Direct) to topic: '{topic_name}'")
        self.logger.info("Waiting for messages... (Press Ctrl+C to stop)")
        
        try:
            while True:
                message = receiver.receive_message()
                if message:
                    payload = message.get_payload_as_string()
                    self.logger.info(f"[Topic: {topic_name}] Received Message: {payload}")
                time.sleep(0.01)
        except KeyboardInterrupt:
            self.logger.info("Ctrl+C detected. Terminating subscriber...")
        finally:
            receiver.terminate()

    def _subscribe_queue(self, queue_name):
        queue = Queue.durable_exclusive_queue(queue_name)
        receiver = self.service.create_persistent_message_receiver_builder()\
            .build(queue)
        
        receiver.start()
        
        self.logger.info(f"Subscribed (Persistent) to queue: '{queue_name}'")
        self.logger.info("Waiting for messages... (Press Ctrl+C to stop)")
        
        try:
            while True:
                message = receiver.receive_message()
                if message:
                    payload = message.get_payload_as_string()
                    self.logger.info(f"[Queue: {queue_name}] Received Message: {payload}")
                    receiver.ack(message)
                time.sleep(0.01)
        except KeyboardInterrupt:
            self.logger.info("Ctrl+C detected. Terminating subscriber...")
        finally:
            receiver.terminate()