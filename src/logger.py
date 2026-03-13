import logging

def setup_logger():
    logger = logging.getLogger("SolaceDebugTool")
    logger.setLevel(logging.DEBUG)

    console = logging.StreamHandler()
    console.setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        '%(asctime)s | %(levelname)s | %(message)s'
    )

    console.setFormatter(formatter)
    logger.addHandler(console)

    return logger