# BankReceiptTracker

An app that reads MY email for firstbank (and others) receipts and formats them into a nice and cozy message into MY telegram bot.

# Configuration

The tracker reads all credentials from environment variables. For the GitHub
Actions workflow, add these as repository secrets:

- `GMAIL_TOKEN`: the JSON contents of the Gmail authorized-user token.
- `GMAIL_CREDENTIALS`: the JSON contents of the Google OAuth client credentials.
- `TELEGRAM_TOKEN`: the Telegram bot token.
- `TELEGRAM_CHAT_ID`: the destination chat ID.

Gmail tokens are refreshed in memory when needed; the app does not read or write
local credential files. Do not commit secret values to the repository.
