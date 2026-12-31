"""Validate repository documentation and tracked file hygiene."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_CONTENT = {
    "README.md": (
        "# AWS Cloud Infrastructure",
        "Terraform",
        "## Security principles",
        "## Cost management",
        "## License",
    ),
    "LICENSE": (
        "MIT License",
        "Mouhamed Almou Inguidazane",
        "Permission is hereby granted",
        "THE SOFTWARE IS PROVIDED",
    ),
    "CHANGELOG.md": (
        "# Changelog",
        "## [Unreleased]",
    ),
    "docs/project-structure.md": (
        "# Project Structure",
        "## Terraform module design",
        "## Sensitive information",
    ),
    ".gitignore": (
        "*.tfstate",
        "*.tfvars",
        "*.tfplan",
        "!.terraform.lock.hcl",
    ),
}


def validate_documentation() -> list[str]:
    """Check required documentation and formatting."""
    failures = []

    for filename, required in REQUIRED_CONTENT.items():
        path = ROOT / filename

        if not path.is_file() or path.is_symlink():
            failures.append(f"Missing regular file: {filename}")
            continue

        content = path.read_text(encoding="utf-8")

        for text in required:
            if text not in content:
                failures.append(f"Missing content in {filename}: {text}")

        if not content.endswith("\n"):
            failures.append(f"Missing final newline: {filename}")

        for number, line in enumerate(content.splitlines(), 1):
            if line.rstrip() != line:
                failures.append(
                    f"Trailing whitespace: {filename}:{number}"
                )

        print(f"Inspected: {filename}")

    return failures


def validate_tracked_files() -> list[str]:
    """Detect tracked paths matching repository exclusion rules."""
    result = subprocess.run(
        [
            "git",
            "ls-files",
            "--cached",
            "--ignored",
            "--exclude-per-directory=.gitignore",
            "-z",
        ],
        cwd=ROOT,
        capture_output=True,
        check=True,
    )

    paths = [
        path.decode("utf-8", errors="replace")
        for path in result.stdout.split(b"\0")
        if path
    ]

    return [
        f"Tracked file matches an exclusion rule: {path}"
        for path in paths
    ]


def main() -> int:
    """Run repository validation."""
    failures = validate_documentation()
    failures.extend(validate_tracked_files())

    print(f"Required files inspected: {len(REQUIRED_CONTENT)}")
    print(f"Validation failures: {len(failures)}")

    for failure in failures:
        print(f"ERROR: {failure}", file=sys.stderr)

    if failures:
        return 1

    print("Repository validation: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
