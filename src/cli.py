import argparse


def get_cli_args():
    parser = argparse.ArgumentParser(
        description="Solace PubSub+ Debugging & Testing CLI Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  Publish to a topic (guaranteed):
    python run.py --mode pub --topic csv/messages/ingest --message "Hello"

  Publish directly to a queue:
    python run.py --mode pub --queue sarthak_queue --message "Hello"

  Publish multiple messages with interval:
    python run.py --mode pub --topic csv/messages/ingest --message "Batch" --count 5 --interval 1

  Subscribe to a topic:
    python run.py --mode sub --topic csv/messages/ingest

  Subscribe to a queue:
    python run.py --mode sub --queue sarthak_queue
"""
    )

    # ── Core Arguments ──
    parser.add_argument(
        "--mode",
        required=True,
        choices=["pub", "sub"],
        help="Mode: pub (publish) or sub (subscribe)"
    )

    parser.add_argument(
        "--topic",
        help="Topic string to publish/subscribe to"
    )

    parser.add_argument(
        "--queue",
        help="Queue name to publish/subscribe to"
    )

    # ── Publishing Arguments ──
    parser.add_argument(
        "--message",
        default="Test message",
        help="Message payload for publishing (default: 'Test message')"
    )

    parser.add_argument(
        "--count",
        type=int,
        default=1,
        help="Number of messages to publish (default: 1)"
    )

    parser.add_argument(
        "--interval",
        type=float,
        default=0.0,
        help="Delay in seconds between messages (default: 0)"
    )

    # ── Connection Overrides ──
    parser.add_argument("--config", default="config/config.yaml", help="Path to config YAML file")
    parser.add_argument("--host", help="Override: Solace broker host URI")
    parser.add_argument("--vpn", help="Override: Message VPN name")
    parser.add_argument("--username", help="Override: Client username")
    parser.add_argument("--password", help="Override: Client password")

    args = parser.parse_args()

    if not args.topic and not args.queue:
        parser.error("You must provide at least one of --topic or --queue.")

    return args