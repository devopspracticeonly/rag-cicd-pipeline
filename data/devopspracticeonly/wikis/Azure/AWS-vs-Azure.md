<html>
<body>
<!--StartFragment--><html><head></head><body><p>Yes. For your <strong>AWS → Azure DevOps/SRE interview preparation</strong>, use this simple mapping:</p>
AWS Service | Azure Equivalent | Short Explanation
-- | -- | --
EC2 | Azure Virtual Machines (VM) | Virtual servers/compute
S3 | Azure Blob Storage | Object/file storage
Lambda | Azure Functions | Serverless compute
VPC | Azure Virtual Network (VNet) | Private networking
EKS | Azure Kubernetes Service (AKS) | Managed Kubernetes
CloudWatch | Azure Monitor | Monitoring, metrics, alerts
CloudTrail | Azure Activity Log | Tracks Azure resource/control-plane activities
IAM | Microsoft Entra ID + Azure RBAC | Identity and access management
RDS | Azure SQL Database / Azure Database services | Managed databases

<h3>🔥 Easy interview mapping</h3><pre><code class="language-text">AWS                    AZURE
-----------------------------------------
EC2          →         Azure VM
S3           →         Blob Storage
Lambda       →         Azure Functions
VPC          →         VNet
EKS          →         AKS
CloudWatch   →         Azure Monitor
CloudTrail   →         Activity Log
IAM          →         Entra ID + RBAC
RDS          →         Azure SQL / DB services</code></pre><h3>Important interview differences</h3><p><strong>CloudWatch vs CloudTrail</strong></p><pre><code class="language-text">CloudWatch
→ Monitoring
→ Metrics
→ Logs
→ Alerts

Azure Monitor
→ Monitoring
→ Metrics
→ Logs
→ Alerts</code></pre><pre><code class="language-text">CloudTrail
→ Who did what?
→ Which API/action?
→ When?
→ On which resource?

Azure Activity Log
→ Who performed an operation?
→ What operation?
→ When?
→ On which Azure resource?</code></pre><p><strong>IAM mapping needs a little more care:</strong></p><p>AWS IAM combines identity and permission concepts. In Azure, the closest practical mapping is:</p><pre><code class="language-text">AWS IAM
   ↓
Microsoft Entra ID → Identity/authentication
        +
Azure RBAC        → Resource permissions/authorization
        +
Managed Identity  → Workload identity</code></pre><p>For an <strong>Azure DevOps/SRE interview</strong>, these are the mappings I'd memorize first:</p><p><strong>EC2 → VM | S3 → Blob | Lambda → Functions | VPC → VNet | EKS → AKS | CloudWatch → Azure Monitor | CloudTrail → Activity Log | IAM → Entra ID/RBAC | RDS → Azure SQL.</strong></p></body></html><!--EndFragment-->
</body>
</html>