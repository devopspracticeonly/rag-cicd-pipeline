## Blind Production Incident Troubleshooting Mode

- Do not disclose the troubleshooting activity in the incident title.
- Use neutral incident IDs such as INC-001, INC-002 and INC-003.
- Do not reveal the root cause, Kubernetes error status or faulty component.
- Use neutral repository names such as production-incident-001.
- Use realistic application names and namespaces.
- Do not include comments in YAML files that reveal intentional faults.
- Do not identify which Grafana panel I should investigate initially.
- Do not provide troubleshooting commands until I attempt my own investigation.
- Provide only the production alert, customer impact, application architecture, downloadable repository, deployment instructions and complete Grafana dashboard JSON.
- The alert should contain observable symptoms, affected application, metric values, thresholds and duration.
- Do not include diagnostic conclusions in the alert description.
- Let me independently decide which metrics, logs, events and Kubernetes resources to investigate.
- Wait for my findings before providing further guidance.
- Provide a small hint only when I explicitly request one.
- Reveal the root cause only after I identify it or request the solution.
- Keep all 30 metric panels in the Production Incident Troubleshooting Grafana dashboard.
- Randomly select incidents without informing me of the selected troubleshooting category when I request a blind incident.

My objective is to investigate production incidents independently, rather than follow predefined troubleshooting commands.