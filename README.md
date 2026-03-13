# Solace PubSub+ Debugging & Testing CLI Tool

A flexible, portable, and easy-to-use CLI tool for debugging and testing Solace PubSub+ messaging workflows. Inspired by SDKPerf and the Solace Try-Me tool.

## Features

- **Publish to Topics** — Send guaranteed (persistent) messages to any topic. Queues with matching topic subscriptions receive them automatically.
- **Publish to Queues** — Send messages directly to a named queue via #P2P/QUE/ convention.
- **Subscribe to Topics** — Listen for messages on a topic in real time (direct receiver).
- **Subscribe to Queues** — Consume messages from a durable queue with automatic acknowledgment (persistent receiver).
- **Batch Publishing** — Send multiple messages with configurable delay.
- **Blocking Acknowledgment** — Uses `publish_await_acknowledgement` for guaranteed delivery confirmation.
- **Connection Overrides** — Override broker settings directly from the CLI.
- **Cross-Platform** — Works on both Windows and Linux.
- **Plug-and-Play** — Minimal setup required.

## Prerequisites

- Python 3.8+
- A Solace PubSub+ Cloud or local broker instance

## Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd Assignment

# Create and activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Configuration

Edit `config/config.yaml` with your Solace broker credentials:

```yaml
host: "tcps://mr-connection-78aj3e23q9s.messaging.solace.cloud:55443"
vpn: "server_gc_mumbai"
username: "solace-cloud-client"
password: "your_password"
```

You can also override any setting via CLI flags (see below).

---

## Usage

### Publish to a Topic

Send a guaranteed message to a topic. Any queue with a matching topic subscription receives it.

```bash
python run.py --mode pub --topic csv/messages/ingest --message "Hello World"
```

### Publish Directly to a Queue

Send a guaranteed message directly to a named queue.

```bash
python run.py --mode pub --queue sarthak_queue --message "Direct to queue"
```

### Publish to Both Topic and Queue

Send a message to both a topic and directly to a queue simultaneously.

```bash
python run.py --mode pub --topic csv/messages/ingest --queue sarthak_queue --message "To both"
```

### Publish Multiple Messages

Send 5 messages with a 1-second delay between each:

```bash
python run.py --mode pub --topic csv/messages/ingest --message "Batch" --count 5 --interval 1
```

### Subscribe to a Topic

Start a real-time listener on a topic:

```bash
python run.py --mode sub --topic csv/messages/ingest
```

### Subscribe to a Queue

Consume messages from a durable queue:

```bash
python run.py --mode sub --queue sarthak_queue
```

### Override Connection Settings

Override any config value directly from the command line:

```bash
python run.py --mode pub --topic test/topic --message "Hello" \
  --host tcps://other-host:55443 --vpn dev_vpn --username dev_user --password dev_pass
```

### View All Options

```bash
python run.py --help
```

---

## Project Structure

```
Assignment/
├── config/
│   └── config.yaml          # Solace connection settings
├── src/
│   ├── cli.py               # CLI argument parser
│   ├── logger.py            # Logging configuration
│   ├── publisher.py         # Topic & Queue publisher (guaranteed delivery)
│   ├── solace_connection.py # Broker connection manager with reconnection
│   └── subscriber.py        # Topic & Queue subscriber
├── run.py                   # Main entry point
├── requirements.txt         # Python dependencies
├── .gitignore
└── README.md
```

## How It Works

| Action | Command | Solace Mechanism |
|---|---|---|
| Publish to topic | `--mode pub --topic X` | PersistentMessagePublisher → Topic.of(X) |
| Publish to queue | `--mode pub --queue X` | PersistentMessagePublisher → #P2P/QUE/X |
| Publish to both | `--mode pub --topic X --queue Y` | Both of the above |
| Subscribe to topic | `--mode sub --topic X` | DirectMessageReceiver + TopicSubscription |
| Subscribe to queue | `--mode sub --queue X` | PersistentMessageReceiver on durable Queue |

> **Note:** Publishing to a topic delivers the message to any queue that has a matching topic subscription configured on the Solace broker. Publishing to a queue via `#P2P/QUE/` sends directly into the queue regardless of subscriptions.

## License

MIT
