import logging

# Configure the logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
)

def get_logger(name):
    """Get a logger with the specified name."""
    return logging.getLogger(name)