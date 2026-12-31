import json
import os
from datetime import datetime, timezone

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials

SCOPES = ['https://www.googleapis.com/auth/gmail.modify']


def _load_secret(name):
    value = os.environ.get(name)
    if not value:
        raise ValueError(f"Required environment secret {name} is not set.")

    try:
        return json.loads(value)
    except json.JSONDecodeError as error:
        raise ValueError(f"Environment secret {name} must contain valid JSON.") from error


def _oauth_client_config(data):
    if not isinstance(data, dict):
        raise ValueError("GMAIL_CREDENTIALS must contain a JSON object.")

    config = data.get('installed') or data.get('web') or data
    if not isinstance(config, dict):
        raise ValueError("GMAIL_CREDENTIALS must contain OAuth client configuration.")
    return config


def authenticate():
    token_data = _load_secret('GMAIL_TOKEN')
    if not isinstance(token_data, dict):
        raise ValueError("GMAIL_TOKEN must contain a JSON object.")

    client_config = _oauth_client_config(_load_secret('GMAIL_CREDENTIALS'))
    expiry = token_data.get('expiry')
    if isinstance(expiry, str):
        try:
            expiry = datetime.fromisoformat(expiry.replace('Z', '+00:00'))
            if expiry.tzinfo is not None:
                expiry = expiry.astimezone(timezone.utc).replace(tzinfo=None)
        except ValueError as error:
            raise ValueError("GMAIL_TOKEN contains an invalid expiry timestamp.") from error

    creds = Credentials(
        token=token_data.get('token'),
        refresh_token=token_data.get('refresh_token'),
        token_uri=client_config.get('token_uri') or token_data.get('token_uri'),
        client_id=client_config.get('client_id') or token_data.get('client_id'),
        client_secret=client_config.get('client_secret') or token_data.get('client_secret'),
        scopes=token_data.get('scopes') or SCOPES,
        expiry=expiry,
    )

    if creds.refresh_token and (creds.expired or not creds.token):
        creds.refresh(Request())

    if not creds.valid:
        raise ValueError(
            "Gmail credentials from GMAIL_TOKEN are invalid or expired and cannot be refreshed."
        )

    return creds
