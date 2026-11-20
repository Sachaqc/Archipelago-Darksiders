from __future__ import annotations

from pathlib import Path
import orjson, pkgutil, re

# Matches: <leading tabs/spaces>"ID":<optional whitespace><value><optional comma><trailing ws + newline>
_ID_LINE_PATTERN = re.compile(r'^([ \t]*"ID"\s*:\s*)([^,\r\n]+)(,?)([ \t]*\r?\n?)$')
_DATA_DIR = Path(__file__).resolve().parent / "data"


def reassign_json_ids(json_file: str | Path, start_id: int) -> None:
    """Replaces sequential 'ID' field values line-by-line in a JSON file inside data/.

    Args:
        json_file: Filename inside the package's 'data/' directory (e.g. 'Crossroads.json').
        start_id: Starting sequential integer ID.
    """
    file_path = _DATA_DIR / json_file
    if not file_path.is_file():
        raise FileNotFoundError(f"JSON file not found: {file_path}")

    current_id = start_id
    updated_lines: list[str] = []

    with file_path.open("r", encoding="utf-8") as f:
        for line in f:
            match = _ID_LINE_PATTERN.match(line)
            if match:
                prefix, _old_val, comma, trailing = match.groups()
                line = f"{prefix}{current_id}{comma}{trailing}"
                current_id += 1
            updated_lines.append(line)

    with file_path.open("w", encoding="utf-8", newline="") as f:
        f.writelines(updated_lines)

def json_read(file_name: str):
    data: bytes | None = pkgutil.get_data(__name__, "data/" + file_name)
    assert data is not None, "Expected data to be bytes, got None"
    return orjson.loads(data)