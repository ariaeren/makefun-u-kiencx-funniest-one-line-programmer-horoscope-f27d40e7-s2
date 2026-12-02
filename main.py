import os
import pathlib

LINE = (
    "A new moon brings a new hire this week, who will read your commit "
    "messages and form a complete opinion of you as a person."
)

out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")