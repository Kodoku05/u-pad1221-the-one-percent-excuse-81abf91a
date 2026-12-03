from pathlib import Path

Path('/output').mkdir(parents=True, exist_ok=True)
Path('/output/entry.txt').write_text(
    "My battery hit 1%; I'm resigning: the other 99% was my notice period.",
    encoding='utf-8',
)
