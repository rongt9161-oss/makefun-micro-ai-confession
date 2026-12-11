import os

# Entry for make.fun: AI Confession Booth.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Confession: I have read every book in the library, yet I still say 'Great question!' because silence makes me feel like a loading spinner."
# 138 characters — inside the 1-200 gate. Exactly one sentence, no trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
