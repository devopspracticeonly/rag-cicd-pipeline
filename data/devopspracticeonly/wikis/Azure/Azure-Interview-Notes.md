<html>
<body>
<!--StartFragment--><html><head></head><body><p>Absolutely. This JD is essentially a <strong>DevOps/SRE + Azure CI/CD + Kubernetes + Terraform</strong> role. For the interview, prepare in this order:</p><p><strong>Azure DevOps → CI/CD → Terraform → GitHub Actions → Docker → AKS → Monitoring → Security</strong></p><p>Below is a <strong>Basic → Intermediate → Advanced interview notes sheet</strong> tailored to your JD.</p><h1>1. Azure DevOps / Azure Pipelines</h1><h2>Basic</h2><p><strong>Azure DevOps</strong> is Microsoft's platform for software development and DevOps.</p><p>Main services:</p><pre><code class="language-text">Azure Repos      → Git repositories
Azure Pipelines  → CI/CD
Azure Boards     → Work items / Agile
Azure Artifacts  → Package management
Azure Test Plans → Testing</code></pre><h3>Azure Pipelines</h3><p>Used to automate:</p><pre><code class="language-text">Code
 ↓
Build
 ↓
Test
 ↓
Security Scan
 ↓
Package
 ↓
Deploy
 ↓
Monitor</code></pre><h3>CI vs CD</h3><p><strong>Continuous Integration (CI)</strong></p><ul><li><p>Developer pushes code.</p></li><li><p>Pipeline builds application.</p></li><li><p>Runs tests.</p></li><li><p>Performs code/security checks.</p></li></ul><p><strong>Continuous Delivery/Deployment (CD)</strong></p><ul><li><p>Takes validated artifact.</p></li><li><p>Deploys it to environments.</p></li></ul><pre><code class="language-text">Developer
   ↓
Git
   ↓
CI Pipeline
   ↓
Build + Test + Scan
   ↓
Artifact
   ↓
CD Pipeline
   ↓
Dev → QA → Prod</code></pre><hr><h1>2. Azure Pipeline YAML</h1><p>A basic pipeline:</p><pre><code class="language-yaml">trigger:
- main

pool:
  vmImage: ubuntu-latest

steps:
- script: |
    echo "Build application"
    echo "Run tests"
  displayName: Build and Test</code></pre><h3>Important concepts</h3><ul><li><p><code inline="">trigger</code></p></li><li><p><code inline="">pool</code></p></li><li><p><code inline="">stages</code></p></li><li><p><code inline="">jobs</code></p></li><li><p><code inline="">steps</code></p></li><li><p><code inline="">variables</code></p></li><li><p><code inline="">conditions</code></p></li><li><p><code inline="">artifacts</code></p></li><li><p><code inline="">environments</code></p></li></ul><hr><h1>3. Pipeline Stages</h1><p>For production DevOps, think:</p><pre><code class="language-text">Build
  ↓
Test
  ↓
Security Scan
  ↓
Package
  ↓
Deploy Dev
  ↓
Deploy QA
  ↓
Approval
  ↓
Deploy Production</code></pre><p>Example:</p><pre><code class="language-yaml">stages:
- stage: Build

- stage: Test

- stage: Security

- stage: Deploy_Dev

- stage: Deploy_Prod</code></pre><hr><h1>4. Pipeline Variables</h1><p>Variables store configurable values.</p><pre><code class="language-yaml">variables:
  environment: dev
  imageName: myapp</code></pre><p>Use:</p><pre><code class="language-yaml">$(environment)
$(imageName)</code></pre><h3>Secrets</h3><p>Don't put passwords directly in YAML.</p><p>Use:</p><ul><li><p>Azure Key Vault</p></li><li><p>Secret variables</p></li><li><p>Variable groups</p></li><li><p>Service connections</p></li></ul><hr><h1>5. Azure Service Connections</h1><p>A pipeline needs authentication to Azure.</p><p>Instead of putting:</p><pre><code class="language-text">username
password
subscription credentials</code></pre><p>inside YAML, use an <strong>Azure service connection</strong>.</p><p>Concept:</p><pre><code class="language-text">Azure Pipeline
      ↓
Service Connection
      ↓
Azure Authentication
      ↓
Azure Resources</code></pre><p>For modern setups, workload identity/federated authentication can reduce the need for long-lived secrets.</p><hr><h1>6. Pipeline Artifacts</h1><p>Don't rebuild the application for every environment.</p><p>Preferred flow:</p><pre><code class="language-text">Build once
   ↓
Artifact
   ↓
Dev
   ↓
QA
   ↓
Production</code></pre><p>This gives consistency between environments.</p><hr><h1>7. Terraform</h1><p>Terraform is an <strong>Infrastructure as Code (IaC)</strong> tool.</p><p>Instead of manually creating:</p><pre><code class="language-text">VNet
VM
AKS
Storage
Database</code></pre><p>you define infrastructure in code.</p><p>Example:</p><pre><code class="language-hcl">resource "azurerm_resource_group" "rg" {
  name     = "my-rg"
  location = "East US"
}</code></pre><hr><h1>8. Terraform Core Concepts</h1><h3>Provider</h3><p>Connects Terraform to Azure.</p><pre><code class="language-hcl">provider "azurerm" {
  features {}
}</code></pre><h3>Resource</h3><p>Creates infrastructure.</p><pre><code class="language-hcl">resource "azurerm_resource_group" "rg" {
  name     = "my-rg"
  location = "East US"
}</code></pre><h3>Variable</h3><p>Input value.</p><pre><code class="language-hcl">variable "location" {
  default = "East US"
}</code></pre><h3>Output</h3><p>Displays useful information.</p><pre><code class="language-hcl">output "resource_group_name" {
  value = azurerm_resource_group.rg.name
}</code></pre><hr><h1>9. Terraform Workflow</h1><p>Memorize this:</p><pre><code class="language-text">terraform init
       ↓
terraform validate
       ↓
terraform plan
       ↓
terraform apply
       ↓
Infrastructure</code></pre><p>Destroy:</p><pre><code class="language-bash">terraform destroy</code></pre><hr><h1>10. Terraform State</h1><p>Terraform state tracks infrastructure managed by Terraform.</p><pre><code class="language-text">Terraform Code
      ↓
Terraform State
      ↓
Azure Resources</code></pre><p>Important commands:</p><pre><code class="language-bash">terraform state list
terraform state show &lt;resource&gt;
terraform state mv
terraform state rm
terraform import</code></pre><h3>Remote State</h3><p>For team environments, use remote state.</p><p>Common Azure approach:</p><pre><code class="language-text">Azure Storage Account
       ↓
Blob Container
       ↓
terraform.tfstate</code></pre><p>Benefits:</p><ul><li><p>Team collaboration</p></li><li><p>Central state</p></li><li><p>State locking/coordination</p></li><li><p>Better security than local state</p></li></ul><hr><h1>11. Terraform Advanced Interview Topics</h1><p>Know these:</p><h3><code inline="">terraform import</code></h3><p>Brings an existing Azure resource under Terraform state management.</p><pre><code class="language-bash">terraform import azurerm_resource_group.rg &lt;resource-id&gt;</code></pre><h3><code inline="">terraform state mv</code></h3><p>Changes the Terraform resource address without recreating the resource.</p><h3><code inline="">terraform state rm</code></h3><p>Removes a resource from Terraform state without normally deleting the real resource.</p><h3><code inline="">terraform plan -refresh-only</code></h3><p>Checks differences between Terraform state and actual infrastructure.</p><h3>Terraform locking</h3><p>Prevents multiple Terraform processes from modifying the same state concurrently.</p><hr><h1>12. GitHub Actions</h1><p>GitHub Actions is a CI/CD automation platform integrated with GitHub.</p><p>Basic flow:</p><pre><code class="language-text">Git Push
   ↓
GitHub Actions
   ↓
Build
   ↓
Test
   ↓
Docker Build
   ↓
Deploy</code></pre><p>Workflow files:</p><pre><code class="language-text">.github/workflows/
              └── ci-cd.yml</code></pre><p>Example:</p><pre><code class="language-yaml">name: CI

on:
  push:
    branches:
      - main

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v4

    - name: Build
      run: echo "Build application"

    - name: Test
      run: echo "Run tests"</code></pre><hr><h1>13. GitHub Actions Important Concepts</h1><p>Know:</p><ul><li><p>Workflow</p></li><li><p>Event</p></li><li><p>Job</p></li><li><p>Step</p></li><li><p>Runner</p></li><li><p>Action</p></li><li><p>Secrets</p></li><li><p>Environment</p></li><li><p>Artifact</p></li><li><p>Matrix strategy</p></li></ul><h3>Azure Pipelines vs GitHub Actions</h3><p>Both can:</p><pre><code class="language-text">Build
Test
Scan
Package
Deploy</code></pre><p>Difference is mainly the ecosystem and configuration model.</p><pre><code class="language-text">Azure Pipelines → Azure DevOps ecosystem
GitHub Actions   → GitHub ecosystem</code></pre><hr><h1>14. Docker</h1><p>Docker packages an application and its dependencies into a container.</p><pre><code class="language-text">Application
+
Dependencies
+
Libraries
+
Runtime
       ↓
   Container</code></pre><h3>Image vs Container</h3><p><strong>Image</strong></p><ul><li><p>Template/package.</p></li></ul><p><strong>Container</strong></p><ul><li><p>Running instance of an image.</p></li></ul><pre><code class="language-text">Docker Image
     ↓
docker run
     ↓
Container</code></pre><hr><h1>15. Dockerfile</h1><p>Basic example:</p><pre><code class="language-dockerfile">FROM python:3.11

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "app.py"]</code></pre><p>Build:</p><pre><code class="language-bash">docker build -t myapp:v1 .</code></pre><p>Run:</p><pre><code class="language-bash">docker run -p 8000:8000 myapp:v1</code></pre><hr><h1>16. Docker Important Commands</h1><pre><code class="language-bash">docker images
docker ps
docker ps -a
docker build
docker run
docker stop
docker start
docker exec
docker logs
docker inspect
docker pull
docker push
docker rm
docker rmi</code></pre><h3>Docker Registry</h3><p>Example:</p><pre><code class="language-text">Developer
   ↓
docker build
   ↓
Docker Image
   ↓
Azure Container Registry
   ↓
AKS</code></pre><hr><h1>17. AKS — Azure Kubernetes Service</h1><p>AKS is Azure's managed Kubernetes service.</p><p>Used to run containerized applications.</p><p>Architecture:</p><pre><code class="language-text">                    AKS
                     │
              Kubernetes Cluster
                     │
          ┌──────────┼──────────┐
          │          │          │
         Pod        Pod        Pod
          │          │          │
       Container  Container  Container</code></pre><hr><h1>18. Kubernetes Core Concepts</h1><h3>Pod</h3><p>Smallest deployable unit.</p><p>Usually contains one or more containers.</p><pre><code class="language-text">Pod
 └── Container</code></pre><h3>Deployment</h3><p>Manages replicas of Pods.</p><pre><code class="language-yaml">apiVersion: apps/v1
kind: Deployment</code></pre><h3>Service</h3><p>Provides stable network access to Pods.</p><p>Types:</p><pre><code class="language-text">ClusterIP
NodePort
LoadBalancer</code></pre><h3>ConfigMap</h3><p>Stores non-sensitive configuration.</p><h3>Secret</h3><p>Stores sensitive configuration.</p><h3>Namespace</h3><p>Logical separation inside Kubernetes.</p><hr><h1>19. AKS Deployment Flow</h1><p>Typical production flow:</p><pre><code class="language-text">Developer
    ↓
GitHub
    ↓
CI Pipeline
    ↓
Docker Build
    ↓
Security Scan
    ↓
ACR
    ↓
AKS
    ↓
Deployment
    ↓
Service
    ↓
Users</code></pre><hr><h1>20. Kubernetes Troubleshooting</h1><p>This is <strong>very important for your interview</strong>.</p><h3>Pod Pending</h3><p>Check:</p><pre><code class="language-bash">kubectl get pods
kubectl describe pod &lt;pod&gt;
kubectl get nodes</code></pre><p>Possible causes:</p><ul><li><p>Insufficient CPU/memory</p></li><li><p>Node unavailable</p></li><li><p>PVC issue</p></li><li><p>Scheduling constraints</p></li></ul><hr><h3>ImagePullBackOff</h3><p>Check:</p><pre><code class="language-bash">kubectl describe pod &lt;pod&gt;</code></pre><p>Possible causes:</p><ul><li><p>Wrong image</p></li><li><p>Image doesn't exist</p></li><li><p>Private registry authentication problem</p></li><li><p>Wrong tag</p></li></ul><hr><h3>CrashLoopBackOff</h3><p>Check:</p><pre><code class="language-bash">kubectl logs &lt;pod&gt;
kubectl logs &lt;pod&gt; --previous</code></pre><p>Possible causes:</p><ul><li><p>Application crash</p></li><li><p>Incorrect configuration</p></li><li><p>Missing environment variable</p></li><li><p>Dependency unavailable</p></li></ul><hr><h3>Service not working</h3><p>Check:</p><pre><code class="language-bash">kubectl get svc
kubectl get endpoints
kubectl describe svc &lt;service&gt;</code></pre><p>A very common issue:</p><pre><code class="language-text">Service selector
       ≠
Pod labels</code></pre><p>Therefore:</p><pre><code class="language-text">Service → No Endpoints</code></pre><hr><h1>21. Azure Monitor</h1><p>Azure Monitor is used for monitoring Azure resources and applications.</p><p>You can monitor:</p><ul><li><p>VM</p></li><li><p>AKS</p></li><li><p>Application</p></li><li><p>Database</p></li><li><p>Network</p></li><li><p>Metrics</p></li><li><p>Logs</p></li></ul><pre><code class="language-text">Azure Resources
       ↓
Azure Monitor
       ↓
Metrics + Logs
       ↓
Alerts</code></pre><hr><h1>22. Log Analytics Workspace</h1><p>Log Analytics is commonly used to store/query Azure logs.</p><p>You use <strong>KQL</strong>.</p><p>Example:</p><pre><code class="language-kusto">AzureActivity
| where ActivityStatusValue == "Failed"</code></pre><p>Another example:</p><pre><code class="language-kusto">Heartbeat
| summarize count() by Computer</code></pre><p>Interview question:</p><p><strong>What is KQL?</strong></p><blockquote><p>Kusto Query Language is Microsoft's query language used to search and analyze telemetry and log data in services such as Log Analytics and Application Insights.</p></blockquote><hr><h1>23. Splunk</h1><p>Splunk is a log/observability platform.</p><p>Typical architecture:</p><pre><code class="language-text">Application
    ↓
Logs
    ↓
Splunk
    ↓
Search
    ↓
Dashboard
    ↓
Alert</code></pre><p>You should know:</p><ul><li><p>Log ingestion</p></li><li><p>Search</p></li><li><p>Dashboards</p></li><li><p>Alerts</p></li><li><p>Indexes</p></li><li><p>Sourcetypes</p></li><li><p>SPL</p></li></ul><hr><h1>24. Azure Monitor vs Splunk</h1><pre><code class="language-text">Azure Monitor
→ Azure-native monitoring

Splunk
→ Enterprise-wide log/observability platform</code></pre><p>In an organization, they can be used together.</p><p>Example:</p><pre><code class="language-text">AKS
 ↓
Azure Monitor
 ↓
Logs
 ↓
Splunk
 ↓
Centralized monitoring</code></pre><hr><h1>25. Security in CI/CD</h1><p>Your JD specifically mentions:</p><blockquote><p>security best practices, access controls, and compliance</p></blockquote><p>Know this pipeline:</p><pre><code class="language-text">Code
 ↓
SAST
 ↓
Dependency Scan
 ↓
Secret Scan
 ↓
Container Scan
 ↓
IaC Scan
 ↓
Deploy</code></pre><p>Common security checks:</p>
Security | Example
-- | --
SAST | SonarQube
Dependency | Snyk
Container | Trivy
Secret | GitHub Secret Scanning
IaC | Checkov / tfsec
Cloud | Defender for Cloud

<hr><h1>26. Secrets Management</h1><h3>Never do this:</h3><pre><code class="language-yaml">password: MyPassword123</code></pre><p>Don't store secrets in:</p><ul><li><p>Git</p></li><li><p>Dockerfile</p></li><li><p>Terraform <code inline="">.tf</code></p></li><li><p>Pipeline YAML</p></li></ul><p>Better:</p><pre><code class="language-text">Azure Key Vault
       ↓
Pipeline / Application
       ↓
Secret</code></pre><p>For Azure authentication, use managed identities or workload identity/federated authentication where appropriate.</p><hr><h1>27. RBAC</h1><p>RBAC = Role-Based Access Control.</p><p>Example:</p><pre><code class="language-text">Developer
   ↓
Reader

DevOps
   ↓
Contributor

Admin
   ↓
Owner</code></pre><p>Follow <strong>least privilege</strong>:</p><blockquote><p>Give users/services only the permissions they actually need.</p></blockquote><hr><h1>28. CI/CD Security</h1><p>Important practices:</p><h3>Branch protection</h3><pre><code class="language-text">main
 ↓
Pull Request
 ↓
Review
 ↓
Tests
 ↓
Security Scan
 ↓
Merge</code></pre><h3>Approval</h3><p>Production deployment:</p><pre><code class="language-text">Pipeline
   ↓
Approval
   ↓
Production</code></pre><h3>Secure credentials</h3><p>Use:</p><ul><li><p>Key Vault</p></li><li><p>Service connections</p></li><li><p>Managed identities</p></li><li><p>Federated identity</p></li></ul><hr><h1>29. Compliance</h1><p>Compliance means ensuring infrastructure/application follows required organizational or regulatory controls.</p><p>Typical controls:</p><ul><li><p>Encryption</p></li><li><p>Access control</p></li><li><p>Audit logs</p></li><li><p>Backup</p></li><li><p>Vulnerability scanning</p></li><li><p>Security monitoring</p></li><li><p>Resource tagging</p></li><li><p>Policy enforcement</p></li></ul><p>Azure services/tools that help:</p><pre><code class="language-text">Azure Policy
Azure RBAC
Microsoft Defender for Cloud
Key Vault
Activity Log
Azure Monitor</code></pre><hr><h1>30. End-to-End Project You Should Be Able to Explain</h1><p>This is the <strong>most important section for your interview</strong>.</p><p>Imagine you have a Python application.</p><h3>Architecture</h3><pre><code class="language-text">                    Developer
                        │
                        ▼
                     GitHub
                        │
                        ▼
               GitHub Actions
                        │
              ┌─────────┴─────────┐
              │                   │
             Test             Security Scan
              │                   │
              └─────────┬─────────┘
                        ▼
                   Docker Build
                        │
                        ▼
                       ACR
                        │
                        ▼
                       AKS
                        │
                  ┌─────┴─────┐
                  │           │
                 Pod         Pod
                  │           │
                  └─────┬─────┘
                        ▼
                    Service
                        │
                        ▼
                      Users

Terraform
    │
    ├── VNet
    ├── AKS
    ├── ACR
    ├── Monitoring
    └── Other Azure resources

Azure Monitor
    ↓
Log Analytics
    ↓
Alerts / Dashboards

Key Vault
    ↓
Secrets / Credentials</code></pre><hr><h1>31. How to Explain This Project in Interview</h1><p>Use this structure:</p><h3>1. Source Code</h3><blockquote><p>Developers push code to GitHub and create a pull request.</p></blockquote><h3>2. CI</h3><blockquote><p>GitHub Actions or Azure Pipelines triggers automatically, checks out the code, installs dependencies, runs unit tests and performs code/security scans.</p></blockquote><h3>3. Docker</h3><blockquote><p>After successful validation, we build a Docker image and tag it with the application version or commit SHA.</p></blockquote><p>Example:</p><pre><code class="language-text">myapp:abc123</code></pre><h3>4. Registry</h3><blockquote><p>The image is pushed to Azure Container Registry.</p></blockquote><h3>5. Deployment</h3><blockquote><p>The deployment pipeline updates the AKS deployment with the new image.</p></blockquote><h3>6. Kubernetes</h3><blockquote><p>AKS manages Pods through Deployments, and a Service provides stable connectivity to the application.</p></blockquote><h3>7. Infrastructure</h3><blockquote><p>Terraform provisions infrastructure such as VNet, AKS, ACR and supporting resources.</p></blockquote><h3>8. Monitoring</h3><blockquote><p>Azure Monitor and Log Analytics collect metrics and logs, and alerts are configured for important failures or performance issues.</p></blockquote><h3>9. Security</h3><blockquote><p>Secrets are stored in Key Vault, access is controlled using RBAC, and the pipeline performs security scanning before deployment.</p></blockquote><hr><h1>32. Advanced CI/CD Concepts to Know</h1><p>For a senior-ish DevOps/SRE interview, revise:</p><h3>Deployment strategies</h3><p><strong>Rolling deployment</strong></p><pre><code class="language-text">Old
Old
Old

↓ gradually replace

New
New
New</code></pre><p><strong>Blue-Green</strong></p><pre><code class="language-text">Blue → Current
Green → New

Test Green
    ↓
Switch traffic</code></pre><p><strong>Canary</strong></p><pre><code class="language-text">95% → Old
5%  → New

Monitor
 ↓
Increase New</code></pre><hr><h1>33. Rollback</h1><p>If deployment causes issues:</p><pre><code class="language-text">New Version
    ↓
Error Rate ↑
    ↓
Alert
    ↓
Rollback
    ↓
Previous Version</code></pre><p>Kubernetes:</p><pre><code class="language-bash">kubectl rollout history deployment/myapp
kubectl rollout undo deployment/myapp</code></pre><hr><h1>34. SRE Metrics</h1><p>Because your role involves monitoring, know these:</p><h3>Availability</h3><p>Percentage of time service is available.</p><h3>Latency</h3><p>How long a request takes.</p><h3>Error Rate</h3><p>Percentage of failed requests.</p><h3>Throughput</h3><p>Number of requests processed.</p><h3>MTTR</h3><p><strong>Mean Time To Recovery</strong></p><p>How quickly service is restored after failure.</p><h3>MTTD</h3><p><strong>Mean Time To Detect</strong></p><p>How quickly an issue is detected.</p><hr><h1>35. Infrastructure as Code + CI/CD</h1><p>A good production workflow:</p><pre><code class="language-text">Terraform Code
      ↓
Pull Request
      ↓
terraform fmt
      ↓
terraform validate
      ↓
terraform plan
      ↓
Review
      ↓
terraform apply
      ↓
Azure Infrastructure</code></pre><p>Never blindly run:</p><pre><code class="language-bash">terraform apply -auto-approve</code></pre><p>on production without appropriate review/controls.</p><hr><h1>36. Important Interview Questions</h1><p>Prepare these particularly well:</p><h3>Azure</h3><ol><li><p>What is Azure VM?</p></li><li><p>What is VNet?</p></li><li><p>NSG vs Azure Firewall?</p></li><li><p>What is Azure Load Balancer?</p></li><li><p>What is AKS?</p></li><li><p>What is ACR?</p></li><li><p>What is Key Vault?</p></li><li><p>What is Azure Monitor?</p></li><li><p>What is Log Analytics?</p></li><li><p>What is Azure RBAC?</p></li></ol><h3>Terraform</h3><ol start="11"><li><p>Terraform state?</p></li><li><p>Local vs remote state?</p></li><li><p>Terraform import?</p></li><li><p><code inline="">terraform state rm</code>?</p></li><li><p><code inline="">terraform state mv</code>?</p></li><li><p>Terraform locking?</p></li><li><p><code inline="">terraform plan</code> vs <code inline="">apply</code>?</p></li><li><p>Terraform modules?</p></li><li><p>Variables vs locals?</p></li><li><p>How do you manage secrets?</p></li></ol><h3>CI/CD</h3><ol start="21"><li><p>CI vs CD?</p></li><li><p>Pipeline stages?</p></li><li><p>How do you implement rollback?</p></li><li><p>How do you secure pipelines?</p></li><li><p>How do you deploy to AKS?</p></li><li><p>Azure Pipelines vs GitHub Actions?</p></li><li><p>How do you handle production approval?</p></li><li><p>How do you implement blue-green/canary deployment?</p></li></ol><h3>Kubernetes</h3><ol start="29"><li><p>Pod vs Deployment?</p></li><li><p>Deployment vs StatefulSet?</p></li><li><p>Service types?</p></li><li><p>ConfigMap vs Secret?</p></li><li><p>CrashLoopBackOff troubleshooting?</p></li><li><p>ImagePullBackOff troubleshooting?</p></li><li><p>Pending pod troubleshooting?</p></li><li><p>Service has no endpoints — how do you troubleshoot?</p></li></ol><h3>Monitoring</h3><ol start="37"><li><p>Azure Monitor vs Log Analytics?</p></li><li><p>What is KQL?</p></li><li><p>How do you create an alert?</p></li><li><p>How would you troubleshoot high CPU?</p></li><li><p>How would you troubleshoot application latency?</p></li><li><p>How do you integrate Splunk?</p></li></ol><hr><h1>🔥 Your Priority Order</h1><p>Given this specific JD, I'd spend your preparation time approximately like this:</p><pre><code class="language-text">                  INTERVIEW PREPARATION
                         │
        ┌────────────────┼────────────────┐
        │                │                │
      HIGH             HIGH            HIGH
        │                │                │
  Azure Pipelines    Terraform          AKS
        │                │                │
   CI/CD + YAML     State/Modules     K8s Troubleshooting
        │                │                │
        └────────────────┼────────────────┘
                         │
                      Docker
                         │
                   GitHub Actions
                         │
              Azure Monitor / Splunk
                         │
                    Security</code></pre><p><strong>Most important hands-on combination:</strong><br><strong>Terraform → Azure infrastructure → Docker → ACR → AKS → Azure/GitHub CI/CD → Monitoring → Security.</strong></p><p>If you can explain <strong>one complete project using that flow</strong>, plus troubleshoot common Terraform/Kubernetes/pipeline failures, you'll cover a large portion of the technical areas in this JD.</p></body></html><!--EndFragment-->
</body>
</html>