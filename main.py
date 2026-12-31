import argparse
import uvicorn
from pathlib import Path
from brains.auraxir import AuraxirBrain
from brains.aurelia import AureliaBrain

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", nargs="?", default="serve")
    args = parser.parse_args()
    data = Path("./agent_data")
    data.mkdir(exist_ok=True)
    auraxir = AuraxirBrain(data)
    aurelia = AureliaBrain(data)
    if args.command == "serve":
        from api.app import create_app
        app = create_app(auraxir, aurelia)
        uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()
