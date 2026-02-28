# Cost Optimization Report — Skynet Ops Audit Service

## Estimated Monthly Cost (Pilot Scale)

| Component | Estimated Cost |
|---|---|
| Compute (container) | $10 |
| Storage (SQLite/small DB) | $2 |
| Logs & Monitoring | $5 |
| Networking | $5 |
| Buffer | $10 |

Estimated Total: ~$32/month

(Target range: $25–$75/month)

## Assumptions
- 5,000–20,000 requests/day
- Pilot scale usage
- Single dev environment

## Cost Controls
- Scale-to-zero for dev environment
- Small container size
- Minimal storage backend (SQLite)
- Short log retention

## Log Retention Strategy
- Dev logs: 3–7 days
- Pilot logs: 7–14 days

## Common Cost Traps Considered
1. Idle compute
2. Over-provisioned DB
3. Excess logging
4. Unused containers
5. Load balancer overhead
6. Storage growth
7. Snapshot accumulation
8. Cross-region traffic

## Teardown Strategy
- Stop containers
- Remove images
- Delete infra via terraform destroy