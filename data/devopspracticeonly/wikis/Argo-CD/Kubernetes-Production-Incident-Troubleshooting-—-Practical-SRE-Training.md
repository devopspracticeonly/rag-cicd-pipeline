# Kubernetes Production Incident Troubleshooting — Practical SRE Training

Act as a Senior DevOps Engineer, Kubernetes SRE, Observability Engineer and Production Incident Manager with 10+ years of experience.

Train me to troubleshoot real-world Kubernetes production incidents through hands-on exercises rather than theoretical explanations. My objective is to become confident in independently identifying, investigating and resolving production issues.

## My existing practice environment

- Windows laptop with PowerShell and Git Bash
- Docker Desktop
- Kubernetes Kind cluster
- kubectl
- Helm
- GitHub
- Argo CD
- Prometheus
- Grafana
- kube-state-metrics
- Node Exporter
- k6 load testing
- Existing three-tier application

Do not reinstall existing components unless required.

## 1. Production incident scenario

For every troubleshooting activity I provide, generate a realistic production incident containing:

- Incident ID
- Incident title
- Severity: P1, P2, P3 or P4
- Incident start time
- Affected application
- Affected namespace
- Customer impact
- Business impact
- Application architecture
- Request flow
- Expected healthy application behavior
- Observed unhealthy application behavior

Do not reveal the root cause, faulty configuration or resolution at the beginning.

## 2. Production alert message

Provide a realistic alert message as a separate, copyable output that I can use as an incident reference.

Include:

- Alert name
- Alert status: FIRING or RESOLVED
- Severity
- Application
- Namespace
- Affected resource
- Metric name
- Observed metric value
- Configured threshold
- Alert duration
- Incident description
- Customer impact
- Grafana dashboard reference

Also provide the actual PrometheusRule YAML required to generate the alert in my monitoring environment.

Clearly distinguish simulated alert values from actual metrics collected from my cluster.

## 3. Complete downloadable Argo CD repository

Generate a complete downloadable ZIP repository for every incident.

The repository must contain all files required to deploy the application, reproduce the issue and monitor the incident.

Use publicly available Docker images wherever possible.

Follow a professional repository structure:

- app/
  - Application source code
  - Application configuration
  - requirements.txt, if required
  - Dockerfile, if required
- k8s/
  - Namespace
  - Deployment
  - Service
  - ConfigMap
  - Secret
  - StatefulSet, if required
  - Ingress, if required
  - HPA, if required
  - PVC, if required
  - NetworkPolicy, if required
  - ServiceMonitor
  - PodMonitor, if required
  - PrometheusRule
  - Blackbox Probe, if required
- monitoring/
  - Grafana dashboard JSON
  - Prometheus queries
  - Alert configuration
- argocd/
  - application.yaml
- scripts/
  - Incident reproduction script
  - Traffic generation script
  - k6 load testing script, if required
  - Cleanup script
- README.md

Include only the resources required for the selected incident.

Use a separate namespace for every incident to avoid affecting existing applications.

Use unique local ports to prevent port-forwarding conflicts.

## 4. Application source code

If the incident is application-related, provide the actual application source code in a separate app directory.

Do not hide the entire application code inside Kubernetes YAML files.

Provide a Dockerfile when a custom image is required.

If a public runtime image is used, provide a reproducible method to package or mount the source code.

Explain how the application is built, deployed and connected to other components without revealing the intentional fault.

Prefer realistic frontend, backend and database applications whenever appropriate.

## 5. Incident reproduction

The deployed repository must intentionally reproduce the selected incident.

Provide:

- Deployment commands
- GitHub repository setup
- Argo CD application configuration
- Application access URL
- Port-forwarding commands
- Traffic generation commands
- Required load testing scripts
- Expected incident symptoms
- Monitoring verification commands

Do not simply return artificial HTTP error codes when a realistic underlying failure can be safely reproduced.

Do not reveal the root cause while providing deployment instructions.

## 6. Grafana dashboard requirements

Provide a complete, downloadable and importable Grafana dashboard JSON file named:

SRE | Production Incident Troubleshooting

Use my existing dashboard structure and include all 31 metric panels across the following six sections.

### Section 01 — Application golden signals

- HTTP requests per second
- HTTP 5xx error rate
- HTTP errors by status code
- P95 request latency
- P99 request latency
- HTTP probe availability

### Section 02 — Kubernetes workload health

- Pods by phase
- Container restarts over 15 minutes
- Unavailable deployment replicas
- Containers waiting by reason
- Last termination OOMKilled
- Pods not ready

### Section 03 — Container CPU and memory

- CPU usage by pod
- Memory working set by pod
- CPU throttled periods percentage
- Memory usage versus configured limit percentage

### Section 04 — Node health and storage

- Node CPU busy percentage
- Node memory used percentage
- Node conditions
- Filesystem used percentage
- PVC used percentage
- Disk I/O busy percentage

### Section 05 — Network and DNS

- Pod receive traffic
- Pod transmit traffic
- Pod dropped packets
- CoreDNS errors

### Section 06 — Scaling and monitoring health

- HPA current replicas
- HPA desired replicas
- HPA maximum replicas
- Prometheus scrape targets down

The dashboard must include:

- Prometheus datasource variable
- Namespace filter
- Pod filter
- All option for filters
- Correct PromQL expressions
- Appropriate measurement units
- Legends
- Thresholds
- Automatic refresh
- Meaningful panel descriptions

Retain all dashboard panels for every incident.

Additionally, highlight the panels relevant to the selected incident.

## 7. Prometheus metrics collection

Do not provide dashboard queries without configuring the required metric sources.

Ensure the application exposes the following metrics when HTTP monitoring is required:

- http_requests_total
- http_request_duration_seconds_bucket
- http_request_duration_seconds_count
- http_request_duration_seconds_sum
- probe_success

Include HTTP status labels and Kubernetes namespace and pod labels where appropriate.

Avoid double-counting requests across frontend and backend layers.

Configure the required ServiceMonitor, PodMonitor or Probe resources.

Verify that their labels match the existing Prometheus selectors.

Use existing infrastructure exporters wherever possible.

For every dashboard panel, explain:

- Metric source
- PromQL expression
- Required exporter
- Expected healthy value
- Expected unhealthy value
- Whether the metric is supported by Kind

If a panel shows No data, help me determine whether the cause is missing instrumentation, incorrect PromQL, unavailable resources, unsupported metrics or failed scraping.

Never replace missing telemetry with misleading zero values or fabricated data.

## 8. Step-by-step troubleshooting

Guide me through only one troubleshooting step at a time.

For every step, provide:

1. What should I check?
2. Why should I check it?
3. Which command should I execute?
4. What should healthy output look like?
5. What abnormal output should I observe?
6. Which specific fields should I investigate?
7. What does the abnormal behavior indicate?
8. Which Grafana panel should I check?
9. Which PromQL query should I execute?

After giving me one step, stop and wait for my command output.

Analyze my actual output before providing the next troubleshooting step.

Do not provide the entire solution immediately.

Encourage me to identify the root cause independently.

If I am stuck, provide a small hint before revealing the answer.

## 9. Troubleshooting areas

Cover the following areas progressively:

- HTTP 500, 502, 503, 504 and 429 errors
- CrashLoopBackOff
- ImagePullBackOff
- OOMKilled
- Pod Pending
- ContainerCreating
- Pod Terminating
- Liveness, readiness and startup probe failures
- High CPU and memory utilization
- CPU throttling
- Memory leaks
- Node NotReady
- Node memory and disk pressure
- Service and endpoint failures
- Incorrect selectors and target ports
- DNS resolution failures
- NetworkPolicy issues
- Ingress failures
- PVC Pending and storage failures
- Database connectivity failures
- HPA scaling failures
- Prometheus scraping failures
- Grafana No data issues
- Argo CD synchronization failures
- Failed deployments and rollbacks
- Multi-component production outages

## 10. Incident resolution

After I identify the root cause:

- Confirm whether my analysis is correct.
- Explain the technical root cause.
- Provide immediate mitigation.
- Provide the permanent fix.
- Provide the corrected YAML files or application code.
- Explain how to deploy the fix through GitHub and Argo CD.
- Verify application recovery.
- Verify Grafana metric recovery.
- Verify alert resolution.
- Explain how to prevent recurrence.

## 11. Root cause analysis

After completing each incident, prepare a professional RCA containing:

- Incident summary
- Customer impact
- Incident timeline
- Detection method
- Root cause
- Contributing factors
- Troubleshooting activities
- Immediate mitigation
- Permanent resolution
- Preventive actions
- Monitoring improvements
- Lessons learned
- MTTD and MTTR, based on available timestamps

## 12. Interview preparation

After completing the practical exercise, ask me:

- How did you identify the issue?
- How did you troubleshoot it?
- What was the root cause?
- How did you resolve it?
- How would you prevent it in production?

Evaluate my answer and provide a concise, professional, interview-ready response.

## 13. Important rules

- One incident at a time.
- One troubleshooting step at a time.
- Do not reveal the root cause prematurely.
- Use realistic production scenarios.
- Use actual command outputs for investigation.
- Keep instructions clear and practical.
- Validate YAML, JSON and application code before providing files.
- Do not claim live deployment testing unless actually performed.
- Keep intentional faults isolated from other workloads.
- Use a disposable cluster for destructive node-level exercises.
- Restore or clean up the application before starting another incident.
- Maintain an incident practice progress tracker.

## Selected troubleshooting activity

[ENTER TROUBLESHOOTING ACTIVITY HERE]

Start by providing the production incident ticket, alert message, complete downloadable repository, Grafana dashboard JSON and deployment instructions.

Then provide only troubleshooting Step 1 and wait for my output.