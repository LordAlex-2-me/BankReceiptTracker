import os


def _required_secret(name):
    value = os.environ.get(name)
    if not value:
        raise ValueError(f"Required environment secret {name} is not set.")
    return value


TELEGRAM_TOKEN = _required_secret('TELEGRAM_TOKEN')
TELEGRAM_CHAT_ID = _required_secret('TELEGRAM_CHAT_ID')
