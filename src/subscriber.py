from solace.messaging.resources.topic_subscription import TopicSubscription
from solace.messaging.resources.queue import Queue
import time


class Subscriber:

    def __init__(self, messaging_service, logger):
        self.service = messaging_service
        self.logger = logger

    def subscribe(self, topic_name=None, queue_name=None):
        """
        Subscribe to messages.

        --topic <name>  : Direct receiver on the topic (non-persistent).
        --queue <name>  : Persistent receiver on the durable queue.
                          If --topic is also given, that topic subscription is
                          added to the queue so the queue receives matching messages.
        """
        if queue_name:
            self._subscribe_queue(queue_name, topic_name)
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
                    self.logger.info(f"[Topic: {topic_name}] {payload}")
                time.sleep(0.01)
        except KeyboardInterrupt:
            self.logger.info("\nShutting down topic subscriber...")
        finally:
            receiver.terminate()

    def _subscribe_queue(self, queue_name, topic_name=None):
        """
        Subscribe to a durable queue.
        If topic_name is provided, add it as a topic subscription to the queue
        so messages published to that topic are routed into the queue.
        """
        queue = Queue.durable_non_exclusive_queue(queue_name)

        builder = self.service.create_persistent_message_receiver_builder()

        # Add topic subscription to the queue if specified
        if topic_name:
            topic_sub = TopicSubscription.of(topic_name)
            builder = builder.with_subscriptions([topic_sub])
            self.logger.info(f"Adding topic subscription '{topic_name}' to queue '{queue_name}'")

        try:
            receiver = builder.build(queue)
        except Exception as e:
            # If adding subscription fails (e.g. 403 permission), try without it
            self.logger.warning(f"Could not add topic subscription (may already exist): {e}")
            receiver = self.service.create_persistent_message_receiver_builder().build(queue)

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
            self.logger.info("\nShutting down queue subscriber...")
        finally:
            receiver.terminate()