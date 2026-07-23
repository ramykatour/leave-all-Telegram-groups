"""
Script to leave all Telegram groups and channels at once
Using the Telethon library

===============================================
Setup steps before running:
===============================================
1. Go to https://my.telegram.org and log in with your phone number
2. Click "API development tools"
3. Create a new app (any name/description)
4. You'll get: api_id and api_hash
5. Put them below in API_ID and API_HASH

===============================================
Install the required library:
===============================================
pip install telethon

===============================================
Run the script:
===============================================
python leave_all_groups.py

First run will ask for your phone number + the login code sent to Telegram
(a session file will be created so you won't need to log in again)
"""

from telethon import TelegramClient
from telethon.tl.functions.channels import LeaveChannelRequest
from telethon.tl.functions.messages import DeleteChatUserRequest
from telethon.tl.types import Channel, Chat
import asyncio

# ==============================
# Your credentials
# ==============================
API_ID = 0000000
API_HASH = "00000000000000000000000000"
SESSION_NAME = "leave_groups_session"

# If you want to keep specific groups, add their exact title here
EXCLUDE_TITLES = [
    # "Group name you want to keep",
]

# Set to False to actually leave (True = test mode, no real leaving)
DRY_RUN = False


async def main():
    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
    await client.start()

    print("Fetching all dialogs...")
    dialogs = await client.get_dialogs()

    groups_and_channels = []
    for dialog in dialogs:
        entity = dialog.entity
        # Skip private user chats - only groups/channels
        if isinstance(entity, (Channel, Chat)):
            groups_and_channels.append(entity)

    print(f"Found {len(groups_and_channels)} groups/channels")

    if DRY_RUN:
        print("\n=== DRY RUN MODE - nothing will actually happen ===\n")

    left_count = 0
    skipped_count = 0

    for entity in groups_and_channels:
        title = getattr(entity, "title", "Unnamed")
        safe_title = title.encode("ascii", "backslashreplace").decode("ascii")

        if title in EXCLUDE_TITLES:
            print(f"SKIP: {safe_title}")
            skipped_count += 1
            continue

        try:
            if DRY_RUN:
                print(f"[DRY RUN] Would leave: {safe_title}")
            else:
                if isinstance(entity, Channel):
                    await client(LeaveChannelRequest(entity))
                elif isinstance(entity, Chat):
                    me = await client.get_me()
                    await client(DeleteChatUserRequest(entity.id, me.id))

                print(f"LEFT: {safe_title}")
                # Small delay to avoid hitting Telegram rate limits
                await asyncio.sleep(1.5)

            left_count += 1

        except Exception as e:
            print(f"ERROR with '{safe_title}': {e}")

    print(f"\n=== DONE ===")
    print(f"Processed: {left_count}")
    print(f"Skipped: {skipped_count}")

    if DRY_RUN:
        print("\nThis was a dry run only. To actually leave the groups,")
        print("open the file and set DRY_RUN = False, then run it again.")

    await client.disconnect()


if __name__ == "__main__":
    asyncio.run(main())