import re
from pathlib import Path


OUTPUTS_DIR = Path("outputs")


def save_plain_text_output(task_number: str, markdown_content: str) -> Path:
    """Convert Markdown analysis to clean plain text and save to outputs/task<N>.txt."""

    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)

    plain_text = re.sub(
        r"^#{1,6}\s+",
        "",
        markdown_content,
        flags=re.MULTILINE,
    )
    plain_text = plain_text.replace("**", "").replace("*", "")
    plain_text = plain_text.replace("---", "=" * 50)

    output_path = OUTPUTS_DIR / f"task{task_number}.txt"
    output_path.write_text(plain_text, encoding="utf-8")

    return output_path
