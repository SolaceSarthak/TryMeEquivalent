import argparse


def get_cli_args():
    parser = argparse.ArgumentParser(
        description="Solace PubSub+ Debugging & Testing CLI Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  ── Publishing ──
  Publish to a topic (routed to queues via topic subscriptions):
    python run.py --mode pub --topic csv/messages/ingest --message "Hello"

  Publish directly to a queue:
    python run.py --mode pub --queue sarthak_queue --message "Hello"

  Publish to both topic AND queue simultaneously:
    python run.py --mode pub --topic csv/messages/ingest --queue sarthak_queue --message "Hello"

  Batch publish with delay:
    python run.py --mode pub --topic csv/messages/ingest --message "Batch" --count 5 --interval 1

  ── Subscribing ──
  Subscribe to a topic (direct, non-persistent):
    python run.py --mode sub --topic csv/messages/ingest

  Subscribe to a queue (persistent, with acknowledgment):
    python run.py --mode sub --queue sarthak_queue

  Subscribe to a queue AND ensure a topic subscription is added to it:
    python run.py --mode sub --queue sarthak_queue --topic csv/messages/ingest
"""
    )

    parser.add_argument("--mode", required=True, choices=["pub", "sub"],
                        help="Mode: pub (publish) or sub (subscribe)")
    parser.add_argument("--topic", help="Topic string to publish/subscribe")
    parser.add_argument("--queue", help="Queue name to publish/subscribe")
    parser.add_argument("--message", default="Test message",
                        help="Message payload for publishing (default: 'Test message')")
    parser.add_argument("--count", type=int, default=1,
                        help="Number of messages to publish (default: 1)")
    parser.add_argument("--interval", type=float, default=0.0,
                        help="Delay in seconds between messages (default: 0)")

    # Connection overrides
    parser.add_argument("--config", default="config/config.yaml", help="Path to config YAML file")
    parser.add_argument("--host", help="Override: Solace broker host URI")
    parser.add_argument("--vpn", help="Override: Message VPN name")
    parser.add_argument("--username", help="Override: Client username")
    parser.add_argument("--password", help="Override: Client password")

    args = parser.parse_args()

    if not args.topic and not args.queue:
        parser.error("You must provide at least one of --topic or --queue.")

    return args