"""Validate repository Git exclusion rules."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

IGNORED = (
    "terraform.tfstate",
    "terraform.tfstate.backup",
    "terraform.tfstate.123456.backup",
    "environments/dev/terraform.tfstate",
    "environments/dev/.terraform.tfstate.lock.info",
    "environments/dev/.terraform/providers/provider",
    "environments/dev/terraform.tfvars",
    "environments/dev/prod.auto.tfvars",
    "environments/dev/secret.tfvars.json",
    "environments/dev/deployment.tfplan",
    "environments/dev/tfplan",
    "environments/dev/tfplan.json",
    "environments/dev/plan.out",
    "environments/dev/backend.hcl",
    "environments/dev/local.tfbackend",
    "override.tf",
    "local_override.tf",
    "crash.log",
    "crash.123.log",
    ".terraformrc",
    "terraform.rc",
    ".env",
    ".env.production",
    ".aws/credentials",
    ".aws/config",
    "credentials",
    "server.pem",
    "private.key",
    "id_rsa",
    "id_ed25519",
    "secrets/config.json",
    ".venv/bin/python",
    "__pycache__/module.pyc",
    ".pytest_cache/results",
    ".vscode/settings.json",
    "artifacts/terraform-output.json",
)

VERSIONABLE = (
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    ".gitignore",
    "environments/dev/main.tf",
    "environments/dev/providers.tf",
    "environments/dev/versions.tf",
    "environments/dev/variables.tf",
    "environments/dev/outputs.tf",
    "environments/dev/.terraform.lock.hcl",
    "environments/dev/terraform.tfvars.example",
    "environments/dev/terraform.tfvars.json.example",
    "modules/networking/main.tf",
    "modules/security/main.tf",
    "modules/compute/main.tf",
    ".env.example",
    "scripts/validate.sh",
    "tests/test_infrastructure.py",
    "docs/project-structure.md",
    "docs/screenshots/deployment.png",
    ".github/workflows/terraform-ci.yml",
)


def is_ignored(path: str) -> bool:
    """Check a path without creating a real file."""
    result = subprocess.run(
        [
            "git",
            "-c",
            "core.excludesFile=/dev/null",
            "check-ignore",
            "--no-index",
            "-q",
            "--",
            path,
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    if result.returncode not in (0, 1):
        raise RuntimeError(f"Git check failed for {path}")

    return result.returncode == 0


def main() -> int:
    """Run all Git exclusion checks."""
    failures = []

    for path in IGNORED:
        if not is_ignored(path):
            failures.append(f"Expected ignored path: {path}")

    for path in VERSIONABLE:
        if is_ignored(path):
            failures.append(f"Expected versionable path: {path}")

    total = len(IGNORED) + len(VERSIONABLE)

    print(f"Exclusion checks: {len(IGNORED)}")
    print(f"Inclusion checks: {len(VERSIONABLE)}")
    print(f"Total checks: {total}")
    print(f"Passed: {total - len(failures)}")
    print(f"Failed: {len(failures)}")

    for failure in failures:
        print(f"ERROR: {failure}", file=sys.stderr)

    if failures:
        return 1

    print("Git ignore validation: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
