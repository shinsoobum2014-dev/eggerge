"""Dataset validation utilities for future ULLM training."""
import json
from pathlib import Path

class UTraining:
    def validate_jsonl(self, path: str):
        file = Path(path)
        if not file.is_file():
            raise FileNotFoundError(path)
        if file.stat().st_size > 10 * 1024 * 1024:
            raise ValueError("Dataset must be 10 MB or smaller for this validator.")
        valid, errors = 0, []
        with file.open("r", encoding="utf-8") as stream:
            for line_number, line in enumerate(stream, 1):
                if not line.strip():
                    continue
                try:
                    row = json.loads(line)
                    if not isinstance(row, dict) or not ({"text","prompt","messages"} & row.keys()):
                        raise ValueError("expected an object with text, prompt, or messages")
                    valid += 1
                except Exception as exc:
                    errors.append({"line":line_number,"error":str(exc)})
        return {"valid_records":valid,"errors":errors,"ready":valid > 0 and not errors}
