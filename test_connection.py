from adt_client import adt_client

models = list(adt_client.list_models())

print(f"Found {len(models)} models")

for model in models:
    print(model.id)