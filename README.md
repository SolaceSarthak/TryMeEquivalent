# Solace Debugging CLI Tool

A flexible, easy-to-use, and portable CLI tool for debugging and testing Solace integrations. Inspired by SDKPerf and Solace Try-Me tool.

## Core Features
* Publish messages directly to topics.
* Publish persistent messages to durable, exclusive queues.
* Subscribe to direct topics and durable queues.
* Re-usable configurations via `config.yaml` or direct CLI overrides.
* Configurable payload, message limit, and wait intervals.

## Prerequisites
* Python 3.8+
* Install the Solace PubSub+ Python API: `solace-pubsubplus`

## Installation
1. Clone the repository and navigate to the root directory.
2. Initialize virtual environment and install dependencies:
   ```bash
   python -m venv venv

   # On Windows
   venv\Scripts\activate
   # On Linux/MacOS
   source venv/bin/activate

   pip install -r requirements.txt
   ```

## Configuration
The default connection logic parses from `config/config.yaml`.
Update the config to specify your credentials, or optionally supply overrides to the CLI script during invocation.

Example `config.yaml`:
```yaml
host: "tcps://mr-connection-78aj3e23q9s.messaging.solace.cloud:55443"
vpn: "server_gc_mumbai"
username: "solace-cloud-client"
password: "your_password"
```

## Usage
Run the script natively via Python. Ensure your virtual environment is activated.

### 1. Publish to a Topic
Publish a single message to a specific topic (`test/topic`):
```bash
python run.py --mode pub --topic test/topic --message "Hello World"
```

Publish 5 messages to a topic with a 1-second delay between them:
```bash
python run.py --mode pub --topic test/topic --message "Batch process" --count 5 --interval 1.0
```

### 2. Publish to a Queue (Persistent)
Publish a message persistently to a durable queue:
```bash
python run.py --mode pub --queue test/queue --message "Important Payload"
```

### 3. Subscribe to a Topic
Start a listener subscribing to a topic:
```bash
python run.py --mode sub --topic test/topic
```

### 4. Subscribe to a Queue
Start a listener subscribing to a queue:
```bash
python run.py --mode sub --queue test/queue
```

### CLI Overrides
You can easily override any configuration properties on-the-fly directly from the command line:

```bash
python run.py --mode pub --topic test/topic --host tcps://other-host.solace.cloud:55443 --vpn "dev_vpn" --username "dev_user" --password "dev_pass"
```

For more details on optional parameters, run:
```bash
python run.py --help
```
