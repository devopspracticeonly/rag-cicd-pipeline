<html>
<body>
<!--StartFragment--><html><head></head><body><h1>Azure DevOps – Very Basic Notes</h1><p>Think of <strong>Azure DevOps</strong> as a platform that helps a development/DevOps team manage <strong>code → build → test → deploy → track work</strong>.</p><h2>1. What is Azure DevOps?</h2><p>Azure DevOps is a set of services provided by Microsoft for software development and DevOps.</p><pre><code class="language-text">Developer
   ↓
Write Code
   ↓
Azure Repos
   ↓
Azure Pipelines
   ↓
Build + Test
   ↓
Deploy
   ↓
Azure / AKS / VM</code></pre><hr><h1>2. Main Azure DevOps Services</h1><p>There are <strong>5 main services</strong> you should remember:</p>
Service | Basic Purpose
-- | --
Azure Repos | Store source code
Azure Pipelines | CI/CD
Azure Boards | Track tasks, bugs, stories
Azure Test Plans | Software testing
Azure Artifacts | Store software packages

<h3>Easy memory</h3><pre><code class="language-text">Repos      → Code
Pipelines  → Build &amp; Deploy
Boards     → Tasks
Test Plans → Testing
Artifacts  → Packages</code></pre><hr><h1>3. Azure Repos</h1><p><strong>Azure Repos</strong> is a source-code repository service.</p><p>It supports Git repositories.</p><p>Example:</p><pre><code class="language-text">Developer
    ↓
git add
    ↓
git commit
    ↓
git push
    ↓
Azure Repos</code></pre><p>You can store:</p><ul><li><p>Application code</p></li><li><p>Terraform code</p></li><li><p>Kubernetes YAML</p></li><li><p>Dockerfiles</p></li><li><p>Pipeline YAML</p></li></ul><hr><h1>4. Azure Pipelines</h1><p><strong>Azure Pipelines</strong> is used to create <strong>CI/CD pipelines</strong>.</p><p>Example:</p><pre><code class="language-text">Developer Push
      ↓
Pipeline Trigger
      ↓
Build
      ↓
Test
      ↓
Security Scan
      ↓
Deploy</code></pre><h3>CI</h3><p><strong>Continuous Integration</strong></p><p>Automatically:</p><ul><li><p>Build code</p></li><li><p>Run tests</p></li><li><p>Validate code</p></li></ul><h3>CD</h3><p><strong>Continuous Delivery/Deployment</strong></p><p>Automatically:</p><ul><li><p>Deploy application</p></li><li><p>Promote application between environments</p></li></ul><hr><h1>5. Pipeline Example</h1><p>Very basic pipeline:</p><pre><code class="language-yaml">trigger:
- main

pool:
  vmImage: ubuntu-latest

steps:
- script: echo "Build application"

- script: echo "Run tests"</code></pre><h3>Important terms</h3><p><strong>Trigger</strong></p><ul><li><p>Decides when pipeline starts.</p></li></ul><p><strong>Agent</strong></p><ul><li><p>Machine that executes pipeline tasks.</p></li></ul><p><strong>Job</strong></p><ul><li><p>Collection of steps.</p></li></ul><p><strong>Step</strong></p><ul><li><p>Individual task/command.</p></li></ul><p><strong>Stage</strong></p><ul><li><p>Logical section of pipeline.</p></li></ul><hr><h1>6. Pipeline Stages</h1><p>A real pipeline might look like:</p><pre><code class="language-text">Build
  ↓
Test
  ↓
Security Scan
  ↓
Deploy Dev
  ↓
Deploy QA
  ↓
Approval
  ↓
Deploy Production</code></pre><hr><h1>7. Azure Pipeline Agent</h1><p>An <strong>agent</strong> is the machine that runs pipeline jobs.</p><p>It executes commands such as:</p><pre><code class="language-bash">terraform plan
docker build
kubectl apply</code></pre><h3>Microsoft-hosted agent</h3><p>Microsoft provides the machine.</p><p>Example:</p><pre><code class="language-yaml">pool:
  vmImage: ubuntu-latest</code></pre><h3>Self-hosted agent</h3><p>Your organization manages the machine.</p><pre><code class="language-text">Azure Pipeline
      ↓
Self-hosted Agent
      ↓
Your Environment</code></pre><hr><h1>8. Azure Boards</h1><p>Azure Boards is used for <strong>project/work tracking</strong>.</p><p>You can create:</p><ul><li><p>Epics</p></li><li><p>Features</p></li><li><p>User Stories</p></li><li><p>Tasks</p></li><li><p>Bugs</p></li></ul><p>Example:</p><pre><code class="language-text">User Story
    ↓
Task
    ↓
Developer works
    ↓
Task completed</code></pre><p>It is similar to tools such as Jira for work tracking.</p><hr><h1>9. Azure Artifacts</h1><p>Azure Artifacts is used to store and share <strong>packages</strong>.</p><p>Examples:</p><ul><li><p>npm packages</p></li><li><p>NuGet packages</p></li><li><p>Maven packages</p></li><li><p>Python packages</p></li></ul><p>Concept:</p><pre><code class="language-text">Build
 ↓
Package
 ↓
Azure Artifacts
 ↓
Application</code></pre><hr><h1>10. Azure Test Plans</h1><p>Used for managing software testing.</p><p>Can be used for:</p><ul><li><p>Test cases</p></li><li><p>Manual testing</p></li><li><p>Test suites</p></li><li><p>Test results</p></li></ul><p>Basic flow:</p><pre><code class="language-text">Application
    ↓
Test Plan
    ↓
Test Cases
    ↓
Test Results</code></pre><hr><h1>11. Azure DevOps Project</h1><p>An Azure DevOps <strong>project</strong> is a workspace for a team/application.</p><p>A project can contain:</p><pre><code class="language-text">Project
│
├── Repos
├── Pipelines
├── Boards
├── Test Plans
└── Artifacts</code></pre><hr><h1>12. Organization</h1><p>At a high level:</p><pre><code class="language-text">Azure DevOps Organization
          ↓
       Project
          ↓
 ┌────────┼─────────┐
Repos  Pipelines   Boards</code></pre><p>An organization is the broader Azure DevOps container, while projects organize work within it.</p><hr><h1>13. Repository and Branch</h1><p>A repository contains your code.</p><p>Branches allow developers to work separately.</p><p>Example:</p><pre><code class="language-text">main
 │
 ├── develop
 │
 ├── feature/login
 │
 └── feature/payment</code></pre><p>Typical workflow:</p><pre><code class="language-text">Feature Branch
      ↓
Pull Request
      ↓
Code Review
      ↓
Pipeline
      ↓
Merge to main</code></pre><hr><h1>14. Pull Request — PR</h1><p>A PR is a request to merge code from one branch into another.</p><p>Example:</p><pre><code class="language-text">feature/login
      ↓
Pull Request
      ↓
main</code></pre><p>PR can have:</p><ul><li><p>Code review</p></li><li><p>Automated tests</p></li><li><p>Build validation</p></li><li><p>Security checks</p></li><li><p>Approval requirements</p></li></ul><hr><h1>15. Service Connection</h1><p>A pipeline needs permission to access external resources.</p><p>For example:</p><pre><code class="language-text">Azure Pipeline
      ↓
Service Connection
      ↓
Azure Subscription
      ↓
AKS / VM / Storage</code></pre><p>It avoids putting Azure credentials directly into pipeline YAML.</p><hr><h1>16. Variables</h1><p>Variables store values used by pipelines.</p><p>Example:</p><pre><code class="language-yaml">variables:
  environment: dev
  appName: myapp</code></pre><p>Use:</p><pre><code class="language-text">$(environment)
$(appName)</code></pre><hr><h1>17. Secrets</h1><p>Never put passwords directly into YAML.</p><p>❌ Don't do:</p><pre><code class="language-yaml">password: MyPassword123</code></pre><p>Better options include:</p><pre><code class="language-text">Azure Key Vault
       ↓
Pipeline
       ↓
Secret</code></pre><hr><h1>18. Environments</h1><p>Azure Pipelines can define deployment environments.</p><p>Example:</p><pre><code class="language-text">Dev
 ↓
QA
 ↓
UAT
 ↓
Production</code></pre><p>Production can have approval/checks before deployment.</p><hr><h1>19. Build Artifact</h1><p>A build artifact is the output produced by the build.</p><p>Example:</p><pre><code class="language-text">Source Code
    ↓
Build
    ↓
Application Package
    ↓
Artifact</code></pre><p>Then the same artifact can be deployed to different environments.</p><hr><h1>20. Azure DevOps + Docker + AKS</h1><p>For your interview, remember this complete flow:</p><pre><code class="language-text">Developer
    ↓
Azure Repos
    ↓
Azure Pipeline
    ↓
Build
    ↓
Test
    ↓
Docker Build
    ↓
Azure Container Registry
    ↓
AKS
    ↓
Application</code></pre><hr><h1>21. Azure DevOps + Terraform</h1><p>Terraform can also run inside Azure Pipelines.</p><pre><code class="language-text">Terraform Code
      ↓
Azure Repos
      ↓
Azure Pipeline
      ↓
terraform init
      ↓
terraform validate
      ↓
terraform plan
      ↓
Approval
      ↓
terraform apply
      ↓
Azure Infrastructure</code></pre><hr><h1>⭐ Very Basic Interview Questions</h1><h3>What is Azure DevOps?</h3><blockquote><p>Azure DevOps is a Microsoft platform that provides tools for source-code management, CI/CD, work tracking, testing and package management.</p></blockquote><h3>What is Azure Repos?</h3><blockquote><p>Azure Repos is used to host and manage Git repositories.</p></blockquote><h3>What is Azure Pipelines?</h3><blockquote><p>Azure Pipelines is used to automate CI/CD processes such as build, test and deployment.</p></blockquote><h3>What is Azure Boards?</h3><blockquote><p>Azure Boards is used to track work items such as tasks, bugs, features and user stories.</p></blockquote><h3>What is Azure Artifacts?</h3><blockquote><p>Azure Artifacts is used to store and manage software packages.</p></blockquote><h3>What is an agent?</h3><blockquote><p>An agent is a machine that executes the jobs and commands defined in a pipeline.</p></blockquote><h3>What is a service connection?</h3><blockquote><p>A service connection provides a secure way for Azure Pipelines to authenticate with external services such as an Azure subscription.</p></blockquote><hr><h2>🔥 One-Minute Revision</h2><pre><code class="language-text">Azure DevOps
│
├── Repos       → Source Code
│
├── Pipelines   → CI/CD
│
├── Boards      → Tasks / Bugs
│
├── Test Plans  → Testing
│
└── Artifacts   → Packages</code></pre><p>And for your specific interview:</p><pre><code class="language-text">Git
 ↓
Azure Repos / GitHub
 ↓
Azure Pipelines
 ↓
Build + Test + Security
 ↓
Docker
 ↓
ACR
 ↓
AKS
 ↓
Azure Monitor</code></pre><p><strong>The 5 words to remember:</strong><br><strong>Repos = Code | Pipelines = CI/CD | Boards = Work | Test Plans = Testing | Artifacts = Packages</strong>.</p></body></html><!--EndFragment-->
</body>
</html>