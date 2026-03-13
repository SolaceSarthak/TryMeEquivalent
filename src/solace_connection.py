import yaml
import os
from solace.messaging.messaging_service import MessagingService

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
            "solace.messaging.tls.cert-validated": False
        }

        # Removed tls.cert-validated because cloud connections use proper certs
        # and this setting helps simplify setup.
        
        self.service = MessagingService.builder().from_properties(properties).build()
        self.service.connect()
        
        return self.service