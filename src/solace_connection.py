import yaml
import os
import logging
from solace.messaging.messaging_service import MessagingService, RetryStrategy

# Suppress noisy Solace internal warnings
logging.getLogger("solace.messaging.core").setLevel(logging.ERROR)
logging.getLogger("solace.messaging.connections").setLevel(logging.ERROR)
logging.getLogger("solace.messaging.receiver").setLevel(logging.ERROR)
logging.getLogger("solace.messaging.publisher").setLevel(logging.ERROR)


class SolaceConnection:

    def __init__(self, config_path="config/config.yaml", host=None, vpn=None, username=None, password=None):
        config = {}
        if os.path.exists(config_path):
            with open(config_path) as f:
                config = yaml.safe_load(f) or {}

        # Allow CLI parameters to override config file values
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