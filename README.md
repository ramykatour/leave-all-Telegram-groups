# Leave All Telegram Groups

A small script that leaves every Telegram group and channel your account is in, in one run, using [Telethon](https://docs.telethon.dev/).

It only touches groups and channels. Private one-to-one chats are left alone, and titles listed in `EXCLUDE_TITLES` are skipped.

## Requirements

- Python 3.8 or newer
- `telethon`

## Setup

1. Install the library:

```bash
pip install telethon
```

2. Get your API credentials from Telegram: open <https://my.telegram.org>, sign in with your phone number, open **API development tools** and create an app. You get an `api_id` and an `api_hash`.

3. Put both in `leave_all_groups.py`:

```python
API_ID = 1234567
API_HASH = "your_api_hash"
```

## Run

```bash
python leave_all_groups.py
```

The first run asks for your phone number and the login code Telegram sends you. It then writes a session file (`leave_groups_session.session`) next to the script, so later runs do not ask again. Keep that file private: it is a live login to your account.

## Before the first real run

`DRY_RUN` is `False` in the script as committed, so the first run really leaves everything. Set it to `True` to preview:

```python
DRY_RUN = True
```

A dry run lists every group and channel it would leave and changes nothing. When the list looks right, set it back to `False` and run it again.

Groups and channels you want to keep go in `EXCLUDE_TITLES`, matched on the exact title:

```python
EXCLUDE_TITLES = [
    "My team chat",
    "Announcements",
]
```

Add anything you own or administer there before you run it.

## What it does, exactly

- Reads every dialog in your account and keeps only groups and channels (`Channel` and `Chat`), skipping private user chats.
- Skips any title in `EXCLUDE_TITLES`.
- Leaves channels with `LeaveChannelRequest`, and groups with `DeleteChatUserRequest`.
- Waits 1.5 seconds between leaves to stay under Telegram's rate limits, and prints any error for a single group without stopping the run.
- Finishes with a count of how many it processed and how many it skipped.
