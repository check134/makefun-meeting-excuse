entry = 'Sorry, my calendar said "tentative," so I treated the meeting like a rumor.'

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
