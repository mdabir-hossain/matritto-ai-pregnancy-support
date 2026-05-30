# Azure Cost And Risk Notes

This document uses cost categories only. Verify current Azure pricing before creating resources.

## Likely Cost Drivers

- always-on compute
- managed PostgreSQL
- container registry storage
- logs and traces
- outbound traffic
- future managed search or LLM services
- orphaned resources left running after demos

## Compute: Container Apps Or App Service

Cost category: free tier possible / low / medium depending on runtime and scale.

Risks:

- always-on instances can keep billing active
- scaling settings can surprise a small portfolio budget
- public ingress increases abuse and monitoring needs
- application logs must avoid raw health text

Cost controls:

- use the smallest viable SKU
- stop or scale down inactive services
- avoid unrestricted public traffic
- use manual deployments for portfolio review

## Database: Azure Database For PostgreSQL Flexible Server

Cost category: low to medium, and can become expensive if left running.

Risks:

- managed database instances can cost more than app hosting
- backups, storage, and retention settings affect cost
- public network access and weak credentials create security risk
- production-like persistence creates privacy and deletion obligations

Cost controls:

- defer managed PostgreSQL until hosted persistence is truly needed
- use short-lived demo data only
- restrict network access
- define backup and deletion rules before storing data

## Azure Container Registry

Cost category: low, but storage and retention still matter.

Risks:

- old images accumulate
- public or overly broad access can expose images
- image tags can drift without release discipline

Cost controls:

- clean up old tags
- keep private registry access
- use clear image versioning

## Monitoring And Logging

Cost category: free tier possible / low, but can become expensive with high volume.

Risks:

- verbose traces can increase cost
- logs can accidentally capture raw health text
- retention periods can create privacy burden

Cost controls:

- log metadata only
- keep retention short for demos
- sample or limit traces
- review log fields before public access

## Future Azure AI Search

Cost category: medium / can become expensive.

Risks:

- managed search adds persistent indexed data
- vector features can increase cost and complexity
- indexing source material requires content and license review

Cost controls:

- keep local hybrid retrieval until there is a clear retrieval-quality reason to upgrade
- test with small, reviewed corpora only
- avoid indexing raw user data

## Future Azure OpenAI

Cost category: can become expensive.

Risks:

- paid token usage
- prompt-injection and unsafe-output risk
- privacy review needed before sending health-like text to a provider
- clinical/content review needed before production guidance

Cost controls:

- keep external LLMs disabled by default
- require explicit provider configuration
- keep SafetyRouter and ResponseValidator around any provider
- run answer evaluations in CI before enabling demo access

## Secrets And Data Warnings

Never commit:

- Azure credentials
- database passwords
- API keys
- production connection strings
- export snapshots
- raw logs
- real health data

Use GitHub Secrets for deployment credentials and Azure Key Vault for runtime secrets in any future cloud deployment.

## Resource Cleanup

Inactive resources should be stopped or deleted. This matters for cost and privacy.

Before ending a hosted-demo experiment:

- stop compute
- remove public ingress if no longer needed
- delete test databases if they contain only fictional data
- rotate any exposed credentials
- confirm logs do not contain raw health text

## Governance Warning

Do not deploy real health-data collection without stronger authentication, access controls, privacy governance, content review, legal review, retention policy, deletion workflows, and operational support.
