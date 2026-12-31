# Project Structure

## Overview

The repository separates environment configuration, reusable Terraform
modules, automation scripts, tests and technical documentation.

The initial deployment targets a single development environment.

## Directory responsibilities

| Directory | Responsibility |
| --- | --- |
| `environments/dev/` | Root Terraform configuration for development |
| `modules/networking/` | VPC, subnets, Internet Gateway and routing |
| `modules/security/` | Network access controls and identity configuration |
| `modules/compute/` | EC2, block storage and instance initialization |
| `scripts/` | Operational and validation automation |
| `tests/` | Automated infrastructure and deployment tests |
| `docs/` | Architecture and operational documentation |
| `docs/screenshots/` | Sanitized deployment evidence |
| `.github/workflows/` | Continuous integration workflows |

Directories are introduced into Git history as their implementation
files become available.

## Terraform module design

### Root module

The development root module coordinates infrastructure provisioning,
provider configuration, module inputs and environment outputs.

### Networking module

The networking module defines the network boundary, subnet allocation,
Internet Gateway and routing configuration.

### Security module

The security module defines network access rules and any required IAM
resources following the principle of least privilege.

### Compute module

The compute module defines the EC2 instance, encrypted root volume,
instance metadata configuration and web server initialization.

## Dependency management

Terraform dependency lock files must be committed to preserve provider
version selections and integrity checksums.

Generated Terraform working directories must remain outside Git.

## Sensitive information

The following data must remain outside version control:

- AWS credentials and authentication material.
- Terraform state files and state backups.
- Saved Terraform execution plans.
- Local environment variable files.
- Private keys and sensitive variable values.
- Local backend configuration containing account-specific information.

Configuration examples must contain safe placeholder values only.

Git ignore rules provide an initial safeguard. Staged changes must also
be reviewed before committing.

## Development workflow

1. Create a GitHub Issue.
2. Create a dedicated branch from the synchronized main branch.
3. Implement a focused change.
4. Run relevant validation and automated tests.
5. Create atomic Conventional Commits.
6. Open a pull request.
7. Review changes and continuous integration results.
8. Merge approved changes.
9. Synchronize the local main branch.

## Infrastructure lifecycle

Infrastructure deployment requires a reviewed Terraform plan,
a cost estimate and explicit approval.

After deployment, the environment must be tested and documented.
Temporary project resources must be destroyed and independently audited
for residual resources.
