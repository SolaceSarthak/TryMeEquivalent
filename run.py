from src.solace_connection import SolaceConnection
from src.publisher import Publisher
from src.subscriber import Subscriber
from src.logger import setup_logger
from src.cli import get_cli_args
import sys


def main():
    args = get_cli_args()
    logger = setup_logger()

    # ── Connect to Solace ──
    conn = SolaceConnection(
        config_path=args.config,
        host=args.host,
        vpn=args.vpn,
        username=args.username,
        password=args.password
    )

    try:
        service = conn.connect()
        logger.info("Connected to Solace Event Broker.")
    except Exception as e:
        logger.error(f"Connection failed: {e}")
        sys.exit(1)

    try:
        # ── Publisher Mode ──
        if args.mode == "pub":
            publisher = Publisher(service, logger)
            publisher.publish(
                topic_name=args.topic,
                queue_name=args.queue,
                payload=args.message,
                count=args.count,
                interval=args.interval
            )

        # ── Subscriber Mode ──
        elif args.mode == "sub":
            subscriber = Subscriber(service, logger)
            subscriber.subscribe(
                topic_name=args.topic,
                queue_name=args.queue
            )

    except Exception as e:
        logger.error(f"Error: {e}")
    finally:
        conn.disconnect()
        logger.info("Disconnected from Solace Event Broker.")


if __name__ == "__main__":
    main()