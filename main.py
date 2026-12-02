import os
import pathlib

LINE = (
    "This week your reviewer will leave one comment on your 400-line "
    "refactor: '?' -- and it will be fair."
)

out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")