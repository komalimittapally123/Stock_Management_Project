"""Reading and saving JSON files."""
import json
import os
import tempfile


def load_json_list(path):
    """Load a list of dicts from a JSON file; return [] if missing/empty."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as fh:
            content = fh.read().strip()
            if not content:
                return []
            data = json.loads(content)
        if not isinstance(data, list):
            raise ValueError("expected a JSON list")
        return data
    except (json.JSONDecodeError, ValueError, OSError) as exc:
        backup = path + ".corrupt"
        try:
            os.replace(path, backup)
            print(f"[!] Could not read {os.path.basename(path)} ({exc}). "
                  f"Saved a copy as {os.path.basename(backup)} and starting empty.")
        except OSError:
            print(f"[!] Could not read {path} ({exc}). Starting empty.")
        return []


def save_json_list(path, data):
    """Write atomically so a crash never leaves a half-written file."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=os.path.dirname(path), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2)
        os.replace(tmp_path, path)
    except OSError as exc:
        print(f"[!] Failed to save {path}: {exc}")
        try:
            os.remove(tmp_path)
        except OSError:
            pass
