import argparse

def get_cli_args():
    parser = argparse.ArgumentParser(description="Solace Debugging CLI Tool")

    parser.add_argument(
        "--mode",
        required=True,
        choices=["pub", "sub"],
        help="Mode: pub (publish) or sub (subscribe)"
    )

    parser.add_argument(
        "--topic",
        help="Topic name to publish/subscribe (use either --topic or --queue)"
    )

    parser.add_argument(
        "--queue",
        help="Queue name to publish/subscribe (use either --topic or --queue)"
    )

    parser.add_argument(
        "--message",
        default="Test message",
        help="Message payload (for publishing)"
    )

    parser.add_argument(
        "--count",
        type=int,
        default=1,
        help="Number of messages to send (for publishing)"
    )

    parser.add_argument(
        "--interval",
        type=float,
        default=0.0,
        help="Interval between messages in seconds (for publishing)"
    )

    # Connection settings overrides
    parser.add_argument("--config", default="config/config.yaml", help="Path to configuration file")
    parser.add_argument("--host", help="Solace Host URI override")
    parser.add_argument("--vpn", help="Solace VPN name override")
    parser.add_argument("--username", help="Solace Client username override")
    parser.add_argument("--password", help="Solace Client password override")

    args = parser.parse_args()
    
    if not args.topic and not args.queue:
        parser.error("At least one of --topic or --queue must be provided.")
        
    return args