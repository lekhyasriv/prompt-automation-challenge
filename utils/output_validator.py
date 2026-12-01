
import json

from pydantic import ValidationError

from schemas import (
    Task1EcommerceOutput,
    Task2MedicalOutput,
    Task3QuantumOutput
)


TASK_SCHEMAS = {
    "ecommerce": Task1EcommerceOutput,
    "medical": Task2MedicalOutput,
    "quantum": Task3QuantumOutput
}


def validate_output(task_name, output):

    if not isinstance(output, str):
        return False, ["Output must be a JSON string."]

    if not output.strip():
        return False, ["Output cannot be empty."]

    schema = TASK_SCHEMAS.get(task_name)

    if schema is None:
        return False, ["Unknown task name."]

    try:
        data = json.loads(output)

    except json.JSONDecodeError as error:
        return False, [
            f"Invalid JSON: {error.msg} at line {error.lineno}, column {error.colno}."
        ]

    try:
        schema.model_validate(data)

    except ValidationError as error:
        errors = [
            f"{'.'.join(str(part) for part in item['loc'])}: {item['msg']}"
            for item in error.errors()
        ]

        return False, errors

    return True, []
