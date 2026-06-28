from adt_client import adt_client
import os
import json
from azure.core.exceptions import HttpResponseError

MODEL_DIR = os.path.join(os.path.dirname(__file__), "models")


def load_model_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def create_models():
    if not os.path.isdir(MODEL_DIR):
        print(f"Model directory not found: {MODEL_DIR}")
        return

    files = [f for f in os.listdir(MODEL_DIR) if f.endswith(".json")]
    if not files:
        print("No model files found in models/")
        return

    for fname in files:
        path = os.path.join(MODEL_DIR, fname)
        model_text = load_model_file(path)
        try:
            model_obj = json.loads(model_text)
        except json.JSONDecodeError as e:
            print(f"Invalid JSON in {fname}: {e}")
            continue

        try:
            result = adt_client.create_models([model_obj])
            created = []
            for r in result:
                # SDK may return objects or dicts
                model_id = getattr(r, "id", None) or r.get("id") if isinstance(r, dict) else None
                created.append(model_id or "<unknown>")
            print(f"Created models from {fname}: {created}")
        except HttpResponseError as e:
            print(f"Failed to create model(s) from {fname}: {e}")
        except Exception as e:
            print(f"Unexpected error while creating model(s) from {fname}: {e}")

    print("Model upload finished.")


if __name__ == "__main__":
    create_models()
