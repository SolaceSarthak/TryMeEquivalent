from solace.messaging.resources.topic import Topic
import time


class Publisher:

    def __init__(self, messaging_service, logger):
        self.service = messaging_service
        self.logger = logger

    def publish(self, topic_name=None, queue_name=None, payload="Test message", count=1, interval=0.0):
        """
        Publish messages to a topic or queue.
        
        - If --topic is provided: publishes a persistent message to that topic.
          Any queue with a matching topic subscription will receive the message.
        - If --queue is provided: publishes a persistent message directly to the
          named queue using the Solace #P2P/QUE/ convention.
        - If both --topic and --queue are provided: publishes a persistent message
          to the topic (which routes to the queue via its topic subscription).
        """
        if topic_name:
            # Publish to a topic - any queue subscribed to this topic will get the message
            self._publish_persistent(topic_name, payload, count, interval, display_name=f"topic '{topic_name}'")
        elif queue_name:
            # Publish directly to the queue using the #P2P/QUE/ convention
            destination_str = f"#P2P/QUE/{queue_name}"
            self._publish_persistent(destination_str, payload, count, interval, display_name=f"queue '{queue_name}'")
        else:
            self.logger.error("No --topic or --queue provided for publishing.")

    def _publish_persistent(self, destination_str, payload, count, interval, display_name=""):
        """Publish guaranteed/persistent message(s) to a destination string."""
        destination = Topic.of(destination_str)
        publisher = self.service.create_persistent_message_publisher_builder().build()
        publisher.start()
        self.logger.info(f"Publishing {count} message(s) to {display_name}...")

        for i in range(count):
            msg_text = f"{payload} [{i+1}/{count}]" if count > 1 else payload
            message = self.service.message_builder().build(msg_text)
            publisher.publish(message, destination)
            self.logger.info(f"  -> Sent: {msg_text}")

            if i < count - 1 and interval > 0:
                time.sleep(interval)

        # Wait for broker acknowledgment before terminating
        time.sleep(1)
        publisher.terminate()
        self.logger.info(f"Publishing complete. {count} message(s) sent to {display_name}.")