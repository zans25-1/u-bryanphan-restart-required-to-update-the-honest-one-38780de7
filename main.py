import os

LINE = (
    "Restart required: I waited until you had 40 unsaved tabs and an 11:58 deadline to ask. "
    "The update is three emojis. [Restart now] [Remind me when I'm busier]"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
