# Cloud Monitoring & Incident Alerting System
Post-MSc project: end-to-end observability for a cloud web service — Prometheus metrics, Grafana dashboards (latency, error rate, CPU/memory, request volume), and tiered alerting. Warning alerts go to a team channel; critical alerts (service down, 5xx rate above 5%) escalate through AWS SNS/Lambda to on-call. Includes runbook notes for each alert so the first responder knows the first three checks.

**Stack:** Prometheus, Grafana, AWS CloudWatch, Lambda, SNS, Docker.
