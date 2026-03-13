# Solace PubSub+ Debugging & Testing CLI Tool

A flexible, portable, and easy-to-use CLI tool for debugging and testing Solace PubSub+ messaging workflows. Inspired by SDKPerf and the Solace Try-Me tool.

## Features

- **Publish to Topics** — Send guaranteed (persistent) messages to any topic.
- **Publish to Queues** — Send messages directly to a named queue.
- **Subscribe to Topics** — Listen for messages on a topic in real time.
- **Subscribe to Queues** — Consume messages from a durable queue with automatic acknowledgment.
- **Batch Publishing** — Send multiple messages with configurable delay.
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

Send a message to a topic. Any queue with a matching topic subscription will receive it.

```bash
python run.py --mode pub --topic csv/messages/ingest --message "Hello World"
```

### Publish Directly to a Queue

Send a message directly to a specific queue by name.

```bash
python run.py --mode pub --queue sarthak_queue --message "Direct to queue"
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
│   ├── publisher.py         # Topic & Queue publisher
│   ├── solace_connection.py # Broker connection manager
│   └── subscriber.py        # Topic & Queue subscriber
├── run.py                   # Main entry point
├── requirements.txt         # Python dependencies
├── .gitignore
└── README.md
```

## How It Works

| Action | Command | Solace Mechanism |
|--------|---------|-----------------|
| Publish to topic | `--mode pub --topic X` | PersistentMessagePublisher → Topic |
| Publish to queue | `--mode pub --queue X` | PersistentMessagePublisher → #P2P/QUE/X |
| Subscribe to topic | `--mode sub --topic X` | DirectMessageReceiver with TopicSubscription |
| Subscribe to queue | `--mode sub --queue X` | PersistentMessageReceiver on durable Queue |

> **Note:** When publishing to a topic, the message is delivered to any queue that has a matching topic subscription configured on the Solace broker.

## License

MIT
