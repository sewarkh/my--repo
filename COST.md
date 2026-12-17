# AKS monthly cost estimate (planning estimate)

This file is a transparent estimate, not a live Azure quote. Prices vary by region, date,
operating-system disk, outbound traffic, support plan, and discounts. Replace the assumptions
with values from the Azure Pricing Calculator before presenting a final number.

## Workload assumptions

- One AKS cluster, one system node pool and one user node pool.
- User pool: 2 small general-purpose Linux nodes running continuously (730 hours/month).
- Two API replicas at baseline; HPA may scale to 6 during load.
- Prometheus/Grafana retained locally for the lab; a production deployment may add managed
  monitoring ingestion and retention charges.
- Standard load balancer, one small OS disk per node, modest outbound traffic.

## Cost model

| Component | Monthly calculation | Estimate |
|---|---:|---:|
| Compute | 2 nodes × 730 h × regional hourly VM price | Enter calculator value |
| Managed disks | 2 × disk monthly price | Enter calculator value |
| Load balancer | monthly LB + rules/data processing | Enter calculator value |
| AKS management tier | cluster management fee, if applicable | Enter calculator value |
| Monitoring/log ingestion | GB ingested × regional price | Enter calculator value |
| Network egress | GB outbound × regional price | Enter calculator value |
| **Total** | Sum of the above | **Calculate after selecting region/SKU** |

## Reproducible estimate

Use https://azure.microsoft.com/pricing/calculator/ and record the date, region, VM SKU,
node count, disk SKU, AKS tier, load balancer, monitoring ingestion, and outbound GB.
A single fixed dollar amount without these assumptions would be misleading.
