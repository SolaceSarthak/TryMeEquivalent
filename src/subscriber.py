from solace.messaging.resources.topic_subscription import TopicSubscription
from solace.messaging.resources.queue import Queue
import time


class Subscriber:

    def __init__(self, messaging_service, logger):
        self.service = messaging_service
        self.logger = logger

    def subscribe(self, topic_name=None, queue_name=None):
        """
        Subscribe to messages from a topic or queue.
        
        - If --topic is provided: subscribes using a Direct receiver (non-persistent).
        - If --queue is provided: subscribes using a Persistent receiver on a durable queue.
        """
        if queue_name:
            self._subscribe_queue(queue_name)
        elif topic_name:
            self._subscribe_topic(topic_name)
        else:
            self.logger.error("No --topic or --queue provided for subscribing.")

    def _subscribe_topic(self, topic_name):
        """Subscribe to a topic using a direct message receiver."""
        topic_sub = TopicSubscription.of(topic_name)
        receiver = self.service.create_direct_message_receiver_builder() \
            .with_subscriptions([topic_sub]) \
            .build()

        receiver.start()

        self.logger.info(f"Subscribed to topic: '{topic_name}' (Direct Receiver)")
        self.logger.info("Waiting for messages... Press Ctrl+C to stop.\n")

        try:
            while True:
                message = receiver.receive_message()
                if message:
                    payload = message.get_payload_as_string()
                    dest = message.get_destination_name() if hasattr(message, 'get_destination_name') else topic_name
                    self.logger.info(f"[Topic: {dest}] {payload}")
                time.sleep(0.01)
        except KeyboardInterrupt:
            self.logger.info("\nCtrl+C detected. Shutting down subscriber...")
        finally:
            receiver.terminate()

    def _subscribe_queue(self, queue_name):
        """Subscribe to a durable queue using a persistent message receiver."""
        queue = Queue.durable_exclusive_queue(queue_name)
        receiver = self.service.create_persistent_message_receiver_builder() \
            .build(queue)

        receiver.start()

        self.logger.info(f"Subscribed to queue: '{queue_name}' (Persistent Receiver)")
        self.logger.info("Waiting for messages... Press Ctrl+C to stop.\n")

        try:
            while True:
                message = receiver.receive_message()
                if message:
                    payload = message.get_payload_as_string()
                    self.logger.info(f"[Queue: {queue_name}] {payload}")
                    receiver.ack(message)
                time.sleep(0.01)
        except KeyboardInterrupt:
            self.logger.info("\nCtrl+C detected. Shutting down subscriber...")
        finally:
            receiver.terminate()