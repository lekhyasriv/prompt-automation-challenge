
import json
from datetime import datetime, timezone
from pathlib import Path


OUTPUT_DIR = Path(__file__).resolve().parents[1] / "outputs"


def convert_to_markdown(data, level=2):

    lines = []

    if isinstance(data, dict):

        for key, value in data.items():

            heading = key.replace("_", " ").title()
            lines.append(f"{'#' * min(level, 6)} {heading}\n")

            lines.append(
                convert_to_markdown(value, level + 1)
            )

    elif isinstance(data, list):

        for index, item in enumerate(data, start=1):

            if isinstance(item, dict):
                lines.append(f"**{index}.**\n")

                for key, value in item.items():
                    label = key.replace("_", " ").title()

                    if isinstance(value, (dict, list)):
                        lines.append(f"- **{label}:**")
                        lines.append(
                            convert_to_markdown(value, level + 1)
                        )
                    else:
                        lines.append(f"- **{label}:** {value}")

                lines.append("")

            else:
                lines.append(f"- {item}")

    else:
        lines.append(str(data))

    return "\n".join(lines)


def export_report(task_name, question, output):

    allowed_tasks = ["ecommerce", "medical", "quantum"]

    if task_name not in allowed_tasks:
        raise ValueError("Unknown task name.")

    try:
        analysis = json.loads(output)

    except (json.JSONDecodeError, TypeError) as error:
        raise ValueError(
            "Cannot export an invalid JSON response."
        ) from error

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    report = {
        "task": task_name,
        "question": question,
        "generated_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "analysis": analysis
    }

    json_path = OUTPUT_DIR / f"{task_name}_report.json"
    markdown_path = OUTPUT_DIR / f"{task_name}_report.md"

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    markdown_content = (
        f"# {task_name.title()} Automation Report\n\n"
        f"**Question:** {question}\n\n"
        f"**Generated at:** {report['generated_at']}\n\n"
        f"---\n\n"
        f"{convert_to_markdown(analysis)}\n"
    )

    with open(markdown_path, "w", encoding="utf-8") as file:
        file.write(markdown_content)

    return json_path, markdown_path
