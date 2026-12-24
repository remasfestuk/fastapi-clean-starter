from __future__ import annotations

import argparse
import shutil
from pathlib import Path

IGNORE_DIRS = {".git", ".venv", "__pycache__", ".pytest_cache", "scripts"}


def init_project(target_dir: Path, project_name: str) -> None:
    root_dir = Path(__file__).resolve().parent.parent
    target_dir.mkdir(parents=True, exist_ok=True)

    for item in root_dir.iterdir():
        if item.name in IGNORE_DIRS:
            continue
        dest = target_dir / item.name
        if item.is_dir():
            shutil.copytree(item, dest, dirs_exist_ok=True)
        else:
            shutil.copy2(item, dest)

    env_example = target_dir / ".env.example"
    env_file = target_dir / ".env"
    if env_example.exists() and not env_file.exists():
        shutil.copy2(env_example, env_file)

    readme = target_dir / "README.md"
    if readme.exists():
        content = readme.read_text(encoding="utf-8")
        lines = content.splitlines()
        if lines and lines[0].startswith("# "):
            lines[0] = f"# {project_name}"
            readme.write_text("\n".join(lines) + "\n", encoding="utf-8")
        else:
            readme.write_text(f"# {project_name}\n\n" + content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Initialize a new project from FastAPI Clean Starter.")
    parser.add_argument("name", help="New project name")
    parser.add_argument("--dest", type=Path, default=Path("../new_fastapi_project"), help="Destination folder")
    args = parser.parse_args()

    init_project(args.dest, args.name)
    print(f"Initialized '{args.name}' at {args.dest.resolve()}")


if __name__ == "__main__":
    main()