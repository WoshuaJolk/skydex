"""Fill template.md with the values that verify.py computes. usage: make_page.py <attachments> <entry.md>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from verify import values
A = Path(sys.argv[1]); Path(sys.argv[2]).write_text((A / "template.md").read_text("utf8").format_map(values(A)), encoding="utf8", newline="\n")
