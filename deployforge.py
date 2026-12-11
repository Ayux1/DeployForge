"""Calculate parallel deployment stages from a service dependency map."""
import argparse
import json
import sys
from pathlib import Path


def plan(services):
    if not isinstance(services, dict) or not services:
        raise ValueError("Expected a nonempty object mapping service names to dependencies")
    pending = {}
    for name, dependencies in services.items():
        if not name.strip() or not isinstance(dependencies, list) or not all(isinstance(d, str) for d in dependencies):
            raise ValueError(f"Invalid service definition: {name!r}")
        missing = set(dependencies) - services.keys()
        if missing:
            raise ValueError(f"{name} references unknown services: {sorted(missing)}")
        pending[name] = set(dependencies)
    stages = []
    completed = set()
    while pending:
        ready = sorted(name for name, deps in pending.items() if deps <= completed)
        if not ready:
            raise ValueError(f"Dependency cycle blocks: {sorted(pending)}")
        stages.append(ready)
        completed.update(ready)
        for name in ready:
            del pending[name]
    return stages


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        stages = plan(json.loads(args.manifest.read_text(encoding="utf8")))
        print(json.dumps({"stages": stages}, indent=2))
    except (OSError, ValueError) as error:
        sys.exit(str(error))
