LINE = "Prod Is Down (Friday deploy, obviously)"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
