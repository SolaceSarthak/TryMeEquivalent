import yaml
import os
import sys
import logging
from solace.messaging.messaging_service import MessagingService, RetryStrategy

# Suppress noisy Solace internal warnings
logging.getLogger("solace.messaging.core").setLevel(logging.ERROR)
logging.getLogger("solace.messaging.connections").setLevel(logging.ERROR)
logging.getLogger("solace.messaging.receiver").setLevel(logging.ERROR)
logging.getLogger("solace.messaging.publisher").setLevel(logging.ERROR)


def get_base_dir():
    """Get the base directory - works for both normal Python and PyInstaller .exe"""
    if getattr(sys, 'frozen', False):
        # Running as compiled .exe — use the directory where the .exe is located
        return os.path.dirname(sys.executable)
    else:
        # Running as normal Python script
        return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class SolaceConnection:

    def __init__(self, config_path="config/config.yaml", host=None, vpn=None, username=None, password=None):
        config = {}

        # Resolve config path relative to the exe/project directory
        if not os.path.isabs(config_path):
            config_path = os.path.join(get_base_dir(), config_path)

        if os.path.exists(config_path):
            with open(config_path) as f:
                config = yaml.safe_load(f) or {}

        self.host = host if host else config.get("host", "")
        self.vpn = vpn if vpn else config.get("vpn", "")
        self.username = username if username else config.get("username", "")
        self.password = password if password else config.get("password", "")
        self.service = None

    def connect(self):
        properties = {
            "solace.messaging.transport.host": self.host,
            "solace.messaging.service.vpn-name": self.vpn,
            "solace.messaging.authentication.scheme.basic.username": self.username,
            "solace.messaging.authentication.scheme.basic.password": self.password,
            "solace.messaging.tls.cert-validated": False,
            "solace.messaging.transport.connection-retries": 3,
            "solace.messaging.transport.reconnection-attempts": 3,
            "solace.messaging.transport.reconnection-attempts-wait-interval": 3000,
        }

        self.service = MessagingService.builder() \
            .from_properties(properties) \
            .with_reconnection_retry_strategy(RetryStrategy.parametrized_retry(20, 3)) \
            .build()

        self.service.connect()
        return self.service

    def disconnect(self):
        if self.service and self.service.is_connected:
            self.service.disconnect()