"""Stub pull — real pull uses ANMOS_PATH + Supabase when available."""
from pathlib import Path
print("Weight pull: set ANMOS_PATH + SUPABASE_* for real bake.")
for brain in ["auraxir", "aurelia"]:
    (Path("weights") / brain).mkdir(parents=True, exist_ok=True)
print("Directories ready for both brains.")
