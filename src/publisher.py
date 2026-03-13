from solace.messaging.resources.topic import Topic
import time


class Publisher:

    def __init__(self, messaging_service, logger):
        self.service = messaging_service
        self.logger = logger

    def publish(self, topic_name=None, queue_name=None, payload="Test message", count=1, interval=0.0):
        """
        Publish guaranteed (persistent) messages.

        --topic <name>   : Publish to the given topic. Any queue with a matching
                           topic subscription receives the message.
        --queue <name>   : Publish directly into the named queue (via Solace
                           #P2P/QUE/ convention).
        Both may be used together: --topic publishes to the topic for queue routing,
        --queue additionally sends a copy directly to the queue.
        """
        if not topic_name and not queue_name:
            self.logger.error("No --topic or --queue provided for publishing.")
            return

        publisher = self.service.create_persistent_message_publisher_builder().build()
        publisher.start()

        try:
            for i in range(count):
                msg_text = f"{payload} [{i+1}/{count}]" if count > 1 else payload
                message = self.service.message_builder().build(msg_text)

                if topic_name:
                    dest = Topic.of(topic_name)
                    publisher.publish_await_acknowledgement(message, dest, 10000)
                    self.logger.info(f"  -> Sent to topic '{topic_name}': {msg_text}")

                if queue_name:
                    # Rebuild message since it was consumed above
                    message_q = self.service.message_builder().build(msg_text)
                    dest_q = Topic.of(f"#P2P/QUE/{queue_name}")
                    publisher.publish_await_acknowledgement(message_q, dest_q, 10000)
                    self.logger.info(f"  -> Sent to queue '{queue_name}': {msg_text}")

                if i < count - 1 and interval > 0:
                    time.sleep(interval)

            self.logger.info(f"Publishing complete. {count} message(s) sent.")
        except Exception as e:
            self.logger.error(f"Publishing failed: {e}")
        finally:
            time.sleep(0.5)
            publisher.terminate()