# AWS Cloud Infrastructure

Reproducible AWS infrastructure built with Terraform for provisioning,
validating and destroying a temporary cloud environment.

This project is part of my DevOps and Cloud Engineering portfolio.

> **Project status:** In development.
> Infrastructure deployment and validation are pending.

## Overview

The objective is to demonstrate how Infrastructure as Code can be used
to manage the lifecycle of an AWS environment through version-controlled
configuration, automated validation and controlled resource cleanup.

The project focuses on networking, compute, security, reproducibility
and cost awareness.

## Planned architecture

The initial environment targets a single Availability Zone in the
Europe (Milan) AWS Region.

| Component | Planned configuration |
| --- | --- |
| AWS Region | `eu-south-1` |
| VPC | `10.10.0.0/16` |
| Public subnet | `10.10.1.0/24` |
| Private subnet | `10.10.2.0/24` |
| Internet connectivity | Internet Gateway |
| Routing | Dedicated route tables |
| Compute | Amazon EC2 |
| Instance type | `t3.micro` |
| Operating system | Ubuntu Server 24.04 LTS |
| Storage | Encrypted 8 GiB gp3 EBS volume |
| Web server | Nginx |
| Network security | Security groups |
| Infrastructure as Code | Terraform |
| Continuous integration | GitHub Actions |

The public subnet will host the web server. The private subnet will
remain available for future internal workloads.

The architecture intentionally uses a single instance and a single
Availability Zone to limit operational complexity and cost.
High availability is outside the scope of the initial release.

## Engineering objectives

- Provision AWS infrastructure through declarative Terraform configuration.
- Separate public and private network segments.
- Apply least-privilege access controls.
- Restrict administrative network access.
- Automate infrastructure formatting and validation.
- Verify web server availability through automated HTTP tests.
- Estimate infrastructure costs before deployment.
- Verify resource cleanup after destruction.

## Infrastructure lifecycle

1. Configure the development environment.
2. Initialize and validate Terraform.
3. Review the infrastructure execution plan.
4. Review estimated costs and obtain deployment approval.
5. Provision the AWS environment.
6. Run infrastructure and application tests.
7. Collect deployment evidence.
8. Publish the release.
9. Destroy the temporary infrastructure.
10. Audit AWS for residual resources.

## Security principles

- Keep AWS credentials outside version control.
- Exclude Terraform state, saved plans and sensitive variable files.
- Avoid hardcoded account identifiers and private keys.
- Restrict inbound traffic to explicitly required services.
- Encrypt persistent block storage.
- Review infrastructure changes before deployment.

## Cost management

The environment is designed for temporary, on-demand deployment.

The initial architecture excludes NAT Gateways, load balancers and
managed databases to reduce recurring costs.

AWS resource pricing and potential additional charges must be reviewed
before provisioning. Promotional credits are excluded from baseline
cost estimates.

Resource cleanup is part of the deployment lifecycle.

## Development workflow

- GitHub Issues for task tracking.
- Dedicated feature branches.
- Conventional Commits.
- Pull requests for integration.
- Automated infrastructure validation before merging.
- Versioned releases and changelog maintenance.

## Related projects

- [Linux Infrastructure Automation](https://github.com/mouhamed-almou/linux-infrastructure-automation)
- [Docker Application Deployment](https://github.com/mouhamed-almou/docker-application-deployment)

## Author

**Mouhamed Almou Inguidazane**

[GitHub](https://github.com/mouhamed-almou)

## License

This project is licensed under the [MIT License](LICENSE).
