Below is a **copyable DevOps learning roadmap** covering the major tools, what each is used for, estimated learning time, and the topics you should learn.

> **Time estimates:** practical interview/job-ready learning, assuming ~2 hours/day. You do **not** need to master every tool. For a DevOps Engineer, focus deeply on Linux + Git + Docker + Kubernetes + AWS/Azure + Terraform + CI/CD + Monitoring.

```text
============================================================
              COMPLETE DEVOPS TOOLS ROADMAP
============================================================

LEVEL 0 — FUNDAMENTALS
============================================================

1. LINUX
------------------------------------------------------------
Use:
- Operating system for most DevOps servers
- Application hosting
- Troubleshooting
- Process, memory, disk and network management

Learning Time: 10–15 days

Topics:
- Linux filesystem
- pwd, ls, cd, cp, mv, rm
- cat, less, head, tail
- grep, awk, sed
- find, locate
- chmod, chown
- Users and groups
- sudo
- Processes
- ps, top, htop
- kill, pkill
- systemctl
- journalctl
- Services
- Package management
- yum/dnf/apt
- Disk management
- df, du
- mount
- File permissions
- SSH
- SCP
- Cron jobs
- Environment variables
- Bash scripting
- Logs
- Networking commands
- curl, wget
- netstat/ss
- nslookup/dig
- Basic troubleshooting


2. NETWORKING
------------------------------------------------------------
Use:
- Understand communication between applications,
  servers and cloud resources

Learning Time: 7–10 days

Topics:
- OSI model
- TCP/IP
- IP address
- Public vs Private IP
- CIDR
- Subnet
- Routing
- Default gateway
- DNS
- DHCP
- TCP vs UDP
- Ports
- HTTP/HTTPS
- TLS/SSL
- Load Balancer
- NAT
- Proxy
- Reverse Proxy
- Firewall
- Security Groups
- Network ACL
- VPN
- VPC basics
- Troubleshooting with:
  ping
  curl
  telnet/nc
  traceroute
  nslookup
  dig


3. PYTHON
------------------------------------------------------------
Use:
- Automation
- AWS automation
- API interaction
- File processing
- Monitoring scripts

Learning Time: 10–15 days

Topics:
- Variables
- Data types
- Lists
- Dictionaries
- Tuples
- Sets
- Conditions
- Loops
- Functions
- Modules
- Exception handling
- File handling
- JSON
- YAML
- Regular expressions
- Requests library
- boto3
- REST APIs
- subprocess
- argparse
- Logging
- Virtual environments
- Basic automation projects


4. BASH / SHELL SCRIPTING
------------------------------------------------------------
Use:
- Linux automation
- Deployment scripts
- CI/CD scripts
- Operational tasks

Learning Time: 5–7 days

Topics:
- Variables
- Conditions
- Loops
- Functions
- Arguments
- Exit codes
- $?
- $0, $1, $@
- grep
- awk
- sed
- cut
- sort
- uniq
- xargs
- Pipes
- Redirection
- Command substitution
- Error handling
- Shell automation


============================================================
LEVEL 1 — SOURCE CODE MANAGEMENT
============================================================

5. GIT
------------------------------------------------------------
Use:
- Source code version control
- Collaboration
- Branching
- Pull requests
- CI/CD trigger

Learning Time: 5–7 days

Topics:
- git init
- git clone
- git status
- git add
- git commit
- git push
- git pull
- git fetch
- git branch
- git checkout
- git switch
- git merge
- git rebase
- git stash
- git reset
- git revert
- git cherry-pick
- git log
- git diff
- Tags
- Remote repository
- Branching strategy
- Merge conflicts
- Pull Requests
- Feature branches
- Release branches
- Git hooks


6. GITHUB
------------------------------------------------------------
Use:
- Git repository hosting
- Pull Requests
- Code review
- CI/CD
- GitHub Actions

Learning Time: 3–5 days

Topics:
- Repository
- Branches
- Pull Requests
- Issues
- Releases
- Tags
- CODEOWNERS
- Branch protection
- Secrets
- Environments
- GitHub Actions
- Webhooks
- GitHub API


7. GITLAB
------------------------------------------------------------
Use:
- Git repository
- CI/CD
- Container registry
- DevSecOps

Learning Time: 3–5 days

Topics:
- Projects
- Groups
- Branches
- Merge Requests
- GitLab CI/CD
- .gitlab-ci.yml
- Variables
- Runners
- Shared runners
- Docker runners
- Artifacts
- Cache
- Environments
- Container Registry
- Deployment


============================================================
LEVEL 2 — CONTAINERS
============================================================

8. DOCKER
------------------------------------------------------------
Use:
- Containerize applications
- Build images
- Run applications consistently

Learning Time: 10–15 days

Topics:
- Container basics
- Image vs Container
- Docker architecture
- Docker Engine
- Docker CLI
- docker run
- docker ps
- docker exec
- docker logs
- docker inspect
- Dockerfile
- FROM
- RUN
- COPY
- ADD
- WORKDIR
- CMD
- ENTRYPOINT
- ENV
- ARG
- EXPOSE
- USER
- Volumes
- Bind mounts
- Networks
- Bridge network
- Port mapping
- Docker Compose
- Multi-stage builds
- Image optimization
- Docker Hub
- Private registry
- Container security
- Docker troubleshooting


9. DOCKER COMPOSE
------------------------------------------------------------
Use:
- Run multiple containers locally
- Application + database environments

Learning Time: 2–3 days

Topics:
- compose.yaml
- Services
- Networks
- Volumes
- Environment variables
- depends_on
- Health checks
- Port mapping
- Build
- Restart policies


10. CONTAINER REGISTRY
------------------------------------------------------------
Examples:
- Docker Hub
- Amazon ECR
- GitHub Container Registry
- GitLab Container Registry

Learning Time: 2–3 days

Topics:
- Repository
- Image tags
- Push
- Pull
- Authentication
- Image scanning
- Lifecycle policies
- Private repositories


============================================================
LEVEL 3 — KUBERNETES
============================================================

11. KUBERNETES
------------------------------------------------------------
Use:
- Container orchestration
- Application deployment
- Scaling
- Self-healing
- Service discovery

Learning Time: 20–30 days

Topics:

Kubernetes Architecture:
- Control Plane
- API Server
- etcd
- Scheduler
- Controller Manager
- kubelet
- kube-proxy
- Container Runtime

Core Objects:
- Pod
- Namespace
- Deployment
- ReplicaSet
- StatefulSet
- DaemonSet
- Job
- CronJob

Networking:
- Service
- ClusterIP
- NodePort
- LoadBalancer
- Ingress
- DNS
- Endpoint / EndpointSlice

Configuration:
- ConfigMap
- Secret
- Environment variables

Storage:
- Volume
- PersistentVolume
- PersistentVolumeClaim
- StorageClass

Scheduling:
- Requests
- Limits
- NodeSelector
- NodeAffinity
- Pod Affinity
- Pod Anti-Affinity
- Taints
- Tolerations

Health:
- Readiness Probe
- Liveness Probe
- Startup Probe

Deployment:
- Rolling Update
- Rollback
- Scaling
- Horizontal Pod Autoscaler

Security:
- ServiceAccount
- RBAC
- Role
- RoleBinding
- ClusterRole
- ClusterRoleBinding
- SecurityContext

Troubleshooting:
- Pending
- CrashLoopBackOff
- ImagePullBackOff
- OOMKilled
- ContainerCreating
- Terminating
- Service with no endpoints
- DNS problems
- Probe failures

Important commands:
- kubectl get
- kubectl describe
- kubectl logs
- kubectl exec
- kubectl apply
- kubectl delete
- kubectl rollout
- kubectl scale
- kubectl top
- kubectl get events


12. HELM
------------------------------------------------------------
Use:
- Kubernetes package management
- Template Kubernetes YAML
- Manage application releases

Learning Time: 5–7 days

Topics:
- Helm architecture
- Chart
- Repository
- Release
- values.yaml
- Chart.yaml
- templates
- Helm functions
- Variables
- Conditionals
- Loops
- Named templates
- helm install
- helm upgrade
- helm rollback
- helm uninstall
- helm list
- helm history
- helm repo
- Helm dependency
- Custom charts


13. EKS
------------------------------------------------------------
Use:
- Managed Kubernetes on AWS

Learning Time: 7–10 days

Topics:
- EKS architecture
- Control plane
- Managed node groups
- Self-managed nodes
- Fargate
- EKS networking
- VPC CNI
- IAM
- EKS access
- Access Entries
- IRSA
- EKS Pod Identity
- Load Balancer Controller
- EBS CSI
- EFS CSI
- Cluster Autoscaler
- Karpenter
- CoreDNS
- kube-proxy
- VPC
- Security Groups
- Private/Public subnets
- ALB
- NLB
- EKS troubleshooting


============================================================
LEVEL 4 — INFRASTRUCTURE AS CODE
============================================================

14. TERRAFORM
------------------------------------------------------------
Use:
- Infrastructure as Code
- Provision cloud infrastructure
- Manage infrastructure consistently

Learning Time: 15–20 days

Topics:
- Terraform architecture
- Providers
- Resources
- Data sources
- Variables
- Outputs
- Locals
- Modules
- Expressions
- Conditions
- for_each
- count
- Dynamic blocks
- Terraform functions
- terraform init
- terraform plan
- terraform apply
- terraform destroy
- terraform validate
- terraform fmt
- State
- Remote state
- State locking
- Backend
- Import
- Drift
- Workspace
- Dependencies
- Lifecycle
- Sensitive values
- Secrets
- Module design
- Terraform best practices


15. TERRAFORM CLOUD / HCP TERRAFORM
------------------------------------------------------------
Use:
- Remote Terraform execution
- State management
- Team collaboration

Learning Time: 2–3 days

Topics:
- Organizations
- Workspaces
- Variables
- State
- Remote runs
- VCS integration
- Policies
- Team access


16. AWS CLOUDFORMATION
------------------------------------------------------------
Use:
- AWS Infrastructure as Code

Learning Time: 5–7 days

Topics:
- Templates
- Parameters
- Resources
- Outputs
- Conditions
- Mappings
- Intrinsic functions
- Stack
- StackSets
- Change Sets
- Drift detection
- Nested stacks


============================================================
LEVEL 5 — CI/CD
============================================================

17. JENKINS
------------------------------------------------------------
Use:
- CI/CD automation
- Build
- Test
- Deploy

Learning Time: 10–15 days

Topics:
- Jenkins architecture
- Controller/Agent
- Jobs
- Freestyle jobs
- Pipeline
- Declarative Pipeline
- Scripted Pipeline
- Jenkinsfile
- Stages
- Steps
- Parameters
- Credentials
- Secrets
- Agents
- Environment variables
- Shared Libraries
- Webhooks
- Git integration
- Docker integration
- Kubernetes integration
- Artifacts
- Approval gates
- Notifications
- Pipeline troubleshooting


18. GITHUB ACTIONS
------------------------------------------------------------
Use:
- CI/CD directly inside GitHub

Learning Time: 4–7 days

Topics:
- Workflow
- Jobs
- Steps
- Actions
- Runners
- Events
- Triggers
- Secrets
- Variables
- Environments
- Matrix builds
- Artifacts
- Caching
- Docker build
- AWS deployment
- Kubernetes deployment
- Reusable workflows


19. GITLAB CI/CD
------------------------------------------------------------
Use:
- CI/CD automation in GitLab

Learning Time: 5–7 days

Topics:
- .gitlab-ci.yml
- Stages
- Jobs
- Runners
- Variables
- Artifacts
- Cache
- Rules
- Conditions
- Environments
- Manual jobs
- Deployment
- Docker-in-Docker
- Kubernetes integration


20. ARGO CD
------------------------------------------------------------
Use:
- GitOps
- Continuous Delivery for Kubernetes

Learning Time: 5–7 days

Topics:
- GitOps
- Argo CD architecture
- Application
- AppProject
- Repository
- Sync
- Automated Sync
- Self-Healing
- Pruning
- Health status
- Sync status
- OutOfSync
- Sync failure
- Rollback
- ApplicationSet
- Helm with Argo CD
- Kustomize with Argo CD
- RBAC
- Multi-cluster deployment


21. ARGO ROLLOUTS
------------------------------------------------------------
Use:
- Advanced Kubernetes deployment strategies

Learning Time: 3–5 days

Topics:
- Blue/Green
- Canary
- Progressive delivery
- Analysis
- Traffic management
- Rollback
- Metrics-based promotion


============================================================
LEVEL 6 — AWS CLOUD
============================================================

22. AWS
------------------------------------------------------------
Use:
- Cloud infrastructure
- Compute
- Networking
- Storage
- Security
- Databases
- Monitoring

Learning Time:
Basic DevOps level: 30–45 days
Strong practical level: 60–90 days

IMPORTANT AWS SERVICES:

Compute:
- EC2
- Auto Scaling
- ECS
- EKS
- Lambda
- Fargate

Networking:
- VPC
- Subnets
- Route Tables
- Internet Gateway
- NAT Gateway
- Security Groups
- NACL
- Route 53
- Elastic Load Balancer
- ALB
- NLB
- VPC Endpoint
- Transit Gateway

Storage:
- S3
- EBS
- EFS

Database:
- RDS
- DynamoDB
- ElastiCache

Security:
- IAM
- KMS
- Secrets Manager
- Systems Manager
- Certificate Manager
- WAF
- GuardDuty
- Security Hub

Monitoring:
- CloudWatch
- CloudTrail
- AWS Config

Containers:
- ECR
- ECS
- EKS
- Fargate

DevOps:
- CodeCommit
- CodeBuild
- CodeDeploy
- CodePipeline

Infrastructure:
- CloudFormation
- Terraform

Important AWS topics:
- IAM users
- IAM roles
- Policies
- Trust relationships
- AssumeRole
- Cross-account access
- S3 policies
- EC2
- AMI
- EBS
- VPC design
- Public/private subnet
- NAT
- Load Balancer
- Route 53
- Auto Scaling
- CloudWatch
- Lambda
- RDS
- S3
- EKS
- Cost optimization
- High availability
- Disaster recovery
- Backup
- Security


============================================================
LEVEL 7 — CONFIGURATION MANAGEMENT
============================================================

23. ANSIBLE
------------------------------------------------------------
Use:
- Server configuration
- Application deployment
- Automation

Learning Time: 7–10 days

Topics:
- Ansible architecture
- Inventory
- Ad-hoc commands
- Playbooks
- Tasks
- Modules
- Variables
- Facts
- Handlers
- Templates
- Jinja2
- Roles
- Ansible Vault
- Loops
- Conditions
- Tags
- Idempotency
- Ansible Galaxy
- Remote execution


24. CHEF
------------------------------------------------------------
Use:
- Infrastructure configuration management

Learning Time: 5–7 days

Topics:
- Chef architecture
- Cookbook
- Recipe
- Resource
- Attribute
- Template
- Chef Server
- Chef Client
- Roles
- Environments

Priority:
LOW for a modern DevOps learner unless required by your project.


25. PUPPET
------------------------------------------------------------
Use:
- Configuration management

Learning Time: 5–7 days

Topics:
- Puppet architecture
- Manifest
- Module
- Class
- Resource
- Hiera
- Puppet Server
- Puppet Agent

Priority:
LOW unless required by your organization.


============================================================
LEVEL 8 — MONITORING & OBSERVABILITY
============================================================

26. PROMETHEUS
------------------------------------------------------------
Use:
- Metrics collection
- Monitoring
- Alerting

Learning Time: 7–10 days

Topics:
- Prometheus architecture
- Metrics
- Targets
- Scraping
- Exporters
- PromQL
- Labels
- Time-series database
- Service discovery
- Alertmanager
- Rules
- Recording rules
- Alerting rules
- Kubernetes monitoring


27. GRAFANA
------------------------------------------------------------
Use:
- Monitoring dashboards
- Visualization
- Metrics analysis

Learning Time: 4–7 days

Topics:
- Datasources
- Prometheus integration
- Dashboards
- Panels
- Queries
- Variables
- Alerts
- Annotations
- Dashboard provisioning
- Kubernetes dashboards


28. ALERTMANAGER
------------------------------------------------------------
Use:
- Prometheus alert management

Learning Time: 2–3 days

Topics:
- Alerts
- Routes
- Receivers
- Grouping
- Silencing
- Inhibition
- Email
- Slack
- Webhooks


29. ELASTIC / ELK STACK
------------------------------------------------------------
Components:
- Elasticsearch
- Logstash
- Kibana

Use:
- Centralized logging
- Log search
- Log analysis

Learning Time: 7–10 days

Topics:
- Elasticsearch
- Index
- Document
- Query
- Logstash
- Beats
- Kibana
- Dashboards
- Log ingestion
- Log parsing
- Filtering
- Searching


30. LOKI
------------------------------------------------------------
Use:
- Kubernetes/container log aggregation

Learning Time: 3–5 days

Topics:
- Loki architecture
- Labels
- Log collection
- Promtail / Grafana Alloy
- LogQL
- Grafana integration
- Kubernetes logging


31. OPENTELEMETRY
------------------------------------------------------------
Use:
- Application observability
- Metrics
- Logs
- Traces

Learning Time: 5–7 days

Topics:
- OpenTelemetry architecture
- Metrics
- Logs
- Traces
- Collectors
- Instrumentation
- Exporters
- OTLP
- Distributed tracing


32. JAEGER
------------------------------------------------------------
Use:
- Distributed tracing

Learning Time: 2–3 days

Topics:
- Traces
- Spans
- Trace IDs
- Service dependencies
- Distributed request flow


============================================================
LEVEL 9 — SECURITY / DEVSECOPS
============================================================

33. SONARQUBE
------------------------------------------------------------
Use:
- Static code analysis
- Code quality
- Security issues

Learning Time: 3–5 days

Topics:
- Projects
- Quality Gates
- Quality Profiles
- Bugs
- Vulnerabilities
- Code Smells
- Coverage
- Duplication
- Sonar Scanner
- CI/CD integration


34. TRIVY
------------------------------------------------------------
Use:
- Container and filesystem vulnerability scanning

Learning Time: 2–3 days

Topics:
- Image scanning
- Filesystem scanning
- Dependency scanning
- Misconfiguration scanning
- Secrets scanning
- CI/CD integration


35. SNYK
------------------------------------------------------------
Use:
- Application and dependency security

Learning Time: 2–3 days

Topics:
- Dependency scanning
- Container scanning
- IaC scanning
- Code security
- Vulnerability management
- CI/CD integration


36. CHECKOV
------------------------------------------------------------
Use:
- Infrastructure-as-Code security scanning

Learning Time: 1–2 days

Topics:
- Terraform scanning
- CloudFormation scanning
- Security policies
- Misconfiguration detection
- CI/CD integration


37. HASHICORP VAULT
------------------------------------------------------------
Use:
- Secret management
- Dynamic credentials

Learning Time: 5–7 days

Topics:
- Vault architecture
- Secrets Engine
- KV secrets
- Policies
- Authentication
- Tokens
- AppRole
- Dynamic secrets
- AWS secrets
- Kubernetes authentication
- Vault Agent
- Secret rotation


============================================================
LEVEL 10 — ARTIFACT MANAGEMENT
============================================================

38. JFROG ARTIFACTORY
------------------------------------------------------------
Use:
- Store and manage build artifacts
- Package management
- Docker images

Learning Time: 3–5 days

Topics:
- Repositories
- Local repository
- Remote repository
- Virtual repository
- Docker registry
- Maven
- npm
- Artifact versioning
- Access control
- CI/CD integration


39. NEXUS
------------------------------------------------------------
Use:
- Artifact repository

Learning Time: 3–5 days

Topics:
- Repository
- Maven
- npm
- Docker
- Raw artifacts
- Repository permissions
- CI/CD integration


============================================================
LEVEL 11 — WEB / BUILD TOOLS
============================================================

40. NGINX
------------------------------------------------------------
Use:
- Web server
- Reverse proxy
- Load balancing
- SSL termination

Learning Time: 3–5 days

Topics:
- nginx.conf
- Server blocks
- Location
- Reverse proxy
- Load balancing
- SSL/TLS
- Headers
- Static files
- Logs
- Health checks


41. APACHE
------------------------------------------------------------
Use:
- Web server

Learning Time: 2–3 days

Topics:
- Virtual hosts
- Configuration
- Modules
- Logs
- SSL
- Reverse proxy


42. MAVEN
------------------------------------------------------------
Use:
- Java build and dependency management

Learning Time: 3–5 days

Topics:
- pom.xml
- Dependencies
- Plugins
- Lifecycle
- Clean
- Compile
- Test
- Package
- Install
- Deploy
- Maven repository


43. GRADLE
------------------------------------------------------------
Use:
- Build automation
- Java/Kotlin projects

Learning Time: 3–5 days

Topics:
- build.gradle
- Dependencies
- Tasks
- Plugins
- Build lifecycle
- Gradle Wrapper


============================================================
LEVEL 12 — CLOUD-NATIVE CONFIGURATION
============================================================

44. KUSTOMIZE
------------------------------------------------------------
Use:
- Kubernetes configuration customization

Learning Time: 2–3 days

Topics:
- Base
- Overlay
- kustomization.yaml
- Patches
- ConfigMap generator
- Secret generator
- Environment-specific deployments


45. JSON / YAML
------------------------------------------------------------
Use:
- Configuration
- Kubernetes manifests
- CI/CD pipelines
- Cloud configuration

Learning Time: 1–2 days

Topics:
- YAML syntax
- Lists
- Maps
- Nested objects
- Strings
- Variables
- JSON objects
- Arrays
- YAML vs JSON


============================================================
LEVEL 13 — SERVICE MESH
============================================================

46. ISTIO
------------------------------------------------------------
Use:
- Service-to-service communication
- Traffic management
- Security
- Observability

Learning Time: 7–10 days

Topics:
- Service Mesh
- Istiod
- Envoy
- Sidecar
- VirtualService
- DestinationRule
- Gateway
- Traffic routing
- Canary deployment
- mTLS
- Authorization
- Observability


47. LINKERD
------------------------------------------------------------
Use:
- Lightweight Kubernetes service mesh

Learning Time: 3–5 days

Topics:
- Service mesh
- Proxy
- Traffic
- mTLS
- Observability
- Routing


============================================================
LEVEL 14 — CLOUD SECURITY / GOVERNANCE
============================================================

48. AWS IAM
------------------------------------------------------------
Use:
- Authentication and authorization

Learning Time: 3–5 days

Topics:
- Users
- Groups
- Roles
- Policies
- Managed policies
- Inline policies
- Trust policies
- AssumeRole
- Cross-account access
- Permission boundaries
- MFA
- Least privilege


49. AWS ORGANIZATIONS
------------------------------------------------------------
Use:
- Multi-account AWS management

Learning Time: 2–4 days

Topics:
- Organization
- Management account
- Member accounts
- OUs
- SCP
- Account governance
- Consolidated billing


50. AWS CONTROL TOWER
------------------------------------------------------------
Use:
- Multi-account AWS governance

Learning Time: 3–5 days

Topics:
- Landing Zone
- OUs
- Guardrails / controls
- Account Factory
- Governance
- Compliance
- Multi-account architecture


51. AWS CONFIG
------------------------------------------------------------
Use:
- Resource configuration and compliance

Learning Time: 2–3 days

Topics:
- Configuration recorder
- Rules
- Compliance
- Conformance packs
- Remediation
- Resource history


52. AWS CLOUDTRAIL
------------------------------------------------------------
Use:
- AWS API activity auditing

Learning Time: 1–2 days

Topics:
- Events
- Management events
- Data events
- Trails
- CloudTrail Lake
- Security auditing


============================================================
LEVEL 15 — INCIDENT MANAGEMENT / SRE
============================================================

53. SPLUNK
------------------------------------------------------------
Use:
- Log analysis
- Monitoring
- Troubleshooting
- Security analytics

Learning Time: 5–7 days

Topics:
- Index
- Search
- SPL
- Fields
- Events
- Dashboards
- Alerts
- Forwarders
- Log ingestion


54. DATADOG
------------------------------------------------------------
Use:
- Infrastructure monitoring
- Application monitoring
- Logs
- APM

Learning Time: 5–7 days

Topics:
- Metrics
- Logs
- APM
- Traces
- Dashboards
- Monitors
- Alerts
- Agents
- Kubernetes monitoring
- AWS integration


55. PAGERDUTY
------------------------------------------------------------
Use:
- Incident management
- On-call
- Alert escalation

Learning Time: 1–2 days

Topics:
- Incidents
- Services
- Escalation policies
- Schedules
- On-call
- Alerts
- Acknowledgement
- Incident response


56. SRE CONCEPTS
------------------------------------------------------------
Use:
- Production reliability
- Incident management
- Availability
- Performance

Learning Time: 7–10 days

Topics:
- SLI
- SLO
- SLA
- Error Budget
- Incident Management
- RCA
- Postmortem
- MTTR
- MTTD
- MTBF
- Availability
- Reliability
- Capacity Planning
- Disaster Recovery
- High Availability
- Observability
- Toil


============================================================
LEVEL 16 — DATABASE BASICS FOR DEVOPS
============================================================

57. SQL
------------------------------------------------------------
Use:
- Database troubleshooting
- Application support
- Data verification

Learning Time: 5–7 days

Topics:
- SELECT
- WHERE
- JOIN
- GROUP BY
- ORDER BY
- INSERT
- UPDATE
- DELETE
- Indexes
- Transactions
- Primary Key
- Foreign Key
- Basic performance troubleshooting


58. REDIS
------------------------------------------------------------
Use:
- Caching
- Session storage
- Fast key-value data

Learning Time: 2–3 days

Topics:
- Keys
- Values
- TTL
- Cache
- Persistence
- Replication
- Redis troubleshooting


============================================================
LEVEL 17 — ADVANCED CI/CD / GITOPS
============================================================

59. GITOPS
------------------------------------------------------------
Use:
- Git as the source of truth for infrastructure/application state

Learning Time: 3–5 days

Topics:
- Git as source of truth
- Pull-based deployment
- Continuous reconciliation
- Argo CD
- Desired vs actual state
- Self-healing
- Drift
- Rollback
- Environment promotion


60. FLUX CD
------------------------------------------------------------
Use:
- Kubernetes GitOps

Learning Time: 3–5 days

Topics:
- GitOps
- Sources
- Kustomization
- HelmRelease
- Reconciliation
- Secrets
- Multi-environment deployment


============================================================
LEVEL 18 — ADVANCED KUBERNETES
============================================================

61. KARPENTER
------------------------------------------------------------
Use:
- Kubernetes node autoscaling on AWS

Learning Time: 3–5 days

Topics:
- NodePools
- NodeClasses
- Provisioners / current APIs
- Instance selection
- Consolidation
- Disruption
- Spot instances
- Capacity types
- EKS integration


62. CLUSTER AUTOSCALER
------------------------------------------------------------
Use:
- Automatically scale Kubernetes nodes

Learning Time: 2–3 days

Topics:
- Node groups
- Scale up
- Scale down
- AWS integration
- Scheduling interaction
- Troubleshooting


63. HORIZONTAL POD AUTOSCALER
------------------------------------------------------------
Use:
- Automatically scale Pods

Learning Time: 1–2 days

Topics:
- CPU-based scaling
- Memory-based scaling
- Custom metrics
- minReplicas
- maxReplicas
- Target utilization


64. VERTICAL POD AUTOSCALER
------------------------------------------------------------
Use:
- Automatically adjust Pod resource requests/limits

Learning Time: 1–2 days

Topics:
- Recommendations
- Resource requests
- Resource limits
- Update modes


============================================================
                 PRIORITY FOR DEVOPS JOBS
============================================================

MUST LEARN DEEPLY
------------------------------------------------------------

1. Linux
2. Networking
3. Git
4. Docker
5. Kubernetes
6. AWS
7. Terraform
8. Jenkins OR GitHub Actions OR GitLab CI/CD
9. Helm
10. Argo CD
11. Prometheus
12. Grafana
13. Python/Bash
14. Ansible
15. Security basics
16. Troubleshooting
17. SRE fundamentals


LEARN AT INTERMEDIATE LEVEL
------------------------------------------------------------

18. AWS EKS
19. AWS IAM
20. AWS VPC
21. AWS CloudWatch
22. AWS S3
23. AWS EC2
24. AWS ALB/NLB
25. AWS Route 53
26. AWS RDS
27. AWS Lambda
28. ECR
29. SonarQube
30. Trivy
31. Vault
32. ELK/Loki
33. Kustomize
34. SQL


LEARN AFTER THE CORE
------------------------------------------------------------

35. Istio
36. Argo Rollouts
37. Karpenter
38. OpenTelemetry
39. Jaeger
40. Datadog
41. Splunk
42. Flux CD
43. Checkov
44. Snyk
45. JFrog
46. Nexus
47. Chef
48. Puppet
49. Linkerd


============================================================
              COMPLETE LEARNING TIME
============================================================

CORE DEVOPS:

Linux              → 10–15 days
Networking         → 7–10 days
Git                → 5–7 days
Python             → 10–15 days
Bash               → 5–7 days
Docker             → 10–15 days
Kubernetes         → 20–30 days
Helm               → 5–7 days
Terraform          → 15–20 days
AWS                → 30–45 days
CI/CD               → 10–15 days
Argo CD             → 5–7 days
Ansible             → 7–10 days
Prometheus          → 7–10 days
Grafana             → 4–7 days
Security            → 5–10 days
SRE                 → 7–10 days

Do NOT simply add all these days together because many
topics overlap.

A realistic path:

3 months:
- Fundamentals
- Git
- Linux
- Docker
- AWS
- Terraform
- CI/CD
- Basic Kubernetes

6 months:
- Strong Kubernetes
- EKS
- Helm
- Argo CD
- Monitoring
- DevSecOps
- Ansible
- SRE
- Production troubleshooting

9–12 months:
- Advanced Kubernetes
- GitOps
- Service Mesh
- Advanced AWS
- Security
- Observability
- Platform Engineering
- SRE


============================================================
             RECOMMENDED DEVOPS PROJECT STACK
============================================================

GitHub
   ↓
GitHub Actions / Jenkins
   ↓
SonarQube
   ↓
Trivy
   ↓
Docker
   ↓
Amazon ECR
   ↓
Terraform
   ↓
AWS EKS
   ↓
Helm
   ↓
Argo CD
   ↓
Prometheus
   ↓
Grafana
   ↓
Alertmanager
   ↓
PagerDuty


============================================================
           REAL-WORLD DEVOPS PROJECT FLOW
============================================================

Developer
    ↓
Git Push
    ↓
Pull Request
    ↓
Code Review
    ↓
CI Pipeline
    ↓
Build
    ↓
Unit Tests
    ↓
SonarQube
    ↓
Security Scan
    ↓
Docker Build
    ↓
Trivy Scan
    ↓
Push Image to ECR
    ↓
Update Helm / Kubernetes Manifest
    ↓
Git Repository
    ↓
Argo CD
    ↓
EKS
    ↓
Deployment
    ↓
Service
    ↓
ALB
    ↓
Application
    ↓
Prometheus
    ↓
Grafana
    ↓
Alertmanager
    ↓
Incident
    ↓
Troubleshooting
    ↓
RCA
    ↓
Fix
    ↓
Git
    ↓
Argo CD Sync


============================================================
             DEVOPS INTERVIEW TOPICS
============================================================

LINUX
- Process troubleshooting
- Memory troubleshooting
- Disk troubleshooting
- CPU troubleshooting
- Service troubleshooting
- Log troubleshooting
- SSH troubleshooting

GIT
- Merge vs rebase
- Reset vs revert
- Stash
- Cherry-pick
- Conflict resolution
- Branching strategy
- Pull Request

DOCKER
- Image vs container
- Dockerfile
- CMD vs ENTRYPOINT
- COPY vs ADD
- Volumes
- Networks
- Multi-stage build
- Container troubleshooting

KUBERNETES
- Pod lifecycle
- Deployment
- ReplicaSet
- StatefulSet
- DaemonSet
- Service
- Ingress
- ConfigMap
- Secret
- PVC
- Probes
- Requests/Limits
- Scheduling
- Taints/Tolerations
- Affinity
- HPA
- Troubleshooting

TERRAFORM
- State
- Backend
- Locking
- Modules
- Variables
- Outputs
- for_each
- count
- Import
- Drift
- Plan vs Apply
- Remote State
- Secrets

AWS
- IAM
- VPC
- EC2
- S3
- RDS
- Lambda
- ALB/NLB
- Route 53
- EKS
- CloudWatch
- CloudTrail
- Config
- Auto Scaling
- Cross-account access

CI/CD
- Pipeline
- Build
- Test
- Artifact
- Deployment
- Approval
- Rollback
- Blue/Green
- Canary
- Secrets
- Webhooks

MONITORING
- Metrics
- Logs
- Traces
- Prometheus
- Grafana
- Alerts
- SLI
- SLO
- SLA
- MTTR
- RCA

SECURITY
- IAM
- RBAC
- Secrets
- Vulnerability scanning
- SonarQube
- Trivy
- Vault
- Least privilege

============================================================
             FINAL DEVOPS SKILL TREE
============================================================

                    DEVOPS ENGINEER
                          │
        ┌─────────────────┼──────────────────┐
        │                 │                  │
      LINUX            CLOUD             NETWORKING
        │                 │                  │
      Bash               AWS                DNS
        │                 │                  │
        └──────────────┬──┴──────────────────┘
                       │
                      GIT
                       │
                  CI/CD TOOLS
                       │
              ┌────────┴────────┐
              │                 │
            Docker          Jenkins/GitHub
              │              Actions/GitLab
              │
          Kubernetes
              │
       ┌──────┼────────┐
       │      │        │
      Helm   EKS     Argo CD
       │      │        │
       └──────┼────────┘
              │
          Terraform
              │
       Infrastructure
              │
      ┌───────┴────────┐
      │                │
 Monitoring         Security
      │                │
 Prometheus          SonarQube
 Grafana             Trivy
 Alertmanager        Vault
      │                │
      └───────┬────────┘
              │
             SRE
              │
      Incident Management
              │
             RCA
              │
      Reliability / Automation
```

**For your DevOps profile, the highest-value sequence is:** **Linux → Git → Docker → AWS → Terraform → Kubernetes → Jenkins/GitLab CI → Helm → Argo CD → Prometheus/Grafana → DevSecOps → SRE.** This gives you a coherent path instead of trying to learn dozens of tools independently.
