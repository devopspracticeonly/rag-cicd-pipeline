<html>
<body>
<!--StartFragment--><html><head></head><body><h1>Azure Virtual Machines — Advanced Notes</h1><p>For <strong>DevOps/SRE interviews</strong>, don't just learn "VM = EC2." You should understand the VM architecture, networking, disks, scaling, availability, security, monitoring, and troubleshooting.</p><hr><h2>1. What is Azure VM?</h2><p><strong>Azure Virtual Machine</strong> is an <strong>IaaS compute service</strong> that provides a virtual server in Azure.</p><p>You control:</p><ul><li><p>OS</p></li><li><p>Packages</p></li><li><p>Applications</p></li><li><p>Users</p></li><li><p>Services</p></li><li><p>Network configuration</p></li><li><p>Disks</p></li></ul><p>Azure manages the underlying physical infrastructure.</p><pre><code class="language-text">Azure Physical Infrastructure
          ↓
     Hypervisor
          ↓
    Azure VM
    ├── OS
    ├── Application
    ├── Disk
    └── Network</code></pre><h3>AWS equivalent</h3><pre><code class="language-text">AWS EC2 → Azure VM</code></pre><hr><h1>2. Azure VM Components</h1><p>A VM normally involves several Azure resources:</p><pre><code class="language-text">Resource Group
│
├── Virtual Machine
│
├── NIC
│    └── Private IP
│
├── Public IP (optional)
│
├── OS Disk
│
├── Data Disk(s)
│
├── VNet
│    └── Subnet
│
└── NSG</code></pre><h3>Important interview point</h3><p><strong>VM itself is not the complete networking configuration.</strong></p><p>The VM connects to a <strong>NIC</strong>, and the NIC connects to a <strong>subnet/VNet</strong>.</p><hr><h1>3. VM Sizes</h1><p>VM size determines resources available to the VM.</p><p>Examples of resources:</p><ul><li><p>vCPU</p></li><li><p>RAM</p></li><li><p>Network bandwidth</p></li><li><p>Temporary storage</p></li><li><p>Maximum data disks</p></li></ul><p>Example concept:</p><pre><code class="language-text">Standard_D2s_v5
       │
       ├── 2 vCPU
       ├── RAM
       ├── Network capability
       └── Disk capability</code></pre><p>Azure provides different VM families for different workloads.</p><h3>Common categories</h3>
Family | Typical use
-- | --
General purpose | Web/application servers
Compute optimized | CPU-heavy workloads
Memory optimized | Large-memory applications
Storage optimized | High disk I/O
GPU | AI/ML, graphics

<hr><h1>4. VM Image</h1><p>An image is used as the starting point for creating a VM.</p><p>Examples:</p><ul><li><p>Ubuntu</p></li><li><p>RHEL</p></li><li><p>Windows Server</p></li><li><p>SUSE Linux</p></li></ul><p>Concept:</p><pre><code class="language-text">Image
 ↓
Create VM
 ↓
OS Disk
 ↓
Running VM</code></pre><p>You can also create <strong>custom images</strong> for standardized deployments.</p><hr><h1>5. Managed Disks</h1><p>Azure VM disks are generally backed by <strong>Azure Managed Disks</strong>.</p><p>Types include:</p><ul><li><p>Standard HDD</p></li><li><p>Standard SSD</p></li><li><p>Premium SSD</p></li><li><p>Premium SSD v2</p></li><li><p>Ultra Disk</p></li></ul><h3>Simplified selection</h3><pre><code class="language-text">Standard HDD
→ Lower-cost workloads

Standard SSD
→ General workloads

Premium SSD
→ Production / performance workloads

Premium SSD v2 / Ultra Disk
→ High-performance workloads</code></pre><hr><h1>6. OS Disk vs Data Disk</h1><h3>OS Disk</h3><p>Contains:</p><ul><li><p>Operating system</p></li><li><p>System files</p></li><li><p>Boot files</p></li></ul><p>Example:</p><pre><code class="language-text">VM
│
└── OS Disk
     └── Ubuntu</code></pre><h3>Data Disk</h3><p>Used for application/data storage.</p><pre><code class="language-text">VM
├── OS Disk
│
├── Data Disk 1
│
└── Data Disk 2</code></pre><p><strong>Interview question:</strong> Why use separate data disks?</p><p><strong>Answer:</strong></p><ul><li><p>Separate OS and application data.</p></li><li><p>Better organization.</p></li><li><p>Independent disk performance/scaling.</p></li><li><p>Easier backup/recovery strategies.</p></li></ul><hr><h1>7. Temporary Disk</h1><p>Some Azure VM sizes provide a <strong>temporary disk</strong>.</p><p>Used for:</p><ul><li><p>Cache</p></li><li><p>Temporary files</p></li><li><p>Scratch data</p></li></ul><h3>Important</h3><p>Do <strong>not</strong> use temporary disk for critical persistent data.</p><pre><code class="language-text">Temporary Disk
→ Temporary/Scratch data
→ Not for critical persistent data</code></pre><hr><h1>8. VM Networking</h1><p>Azure VM networking normally looks like:</p><pre><code class="language-text">Internet
   ↓
Public IP
   ↓
NIC
   ↓
Subnet
   ↓
VNet
   ↓
VM</code></pre><p>A VM can have:</p><h3>Private IP</h3><p>Used for communication inside the VNet/private network.</p><h3>Public IP</h3><p>Used when internet-facing connectivity is required.</p><p><strong>Best practice:</strong> Don't expose management ports directly to the internet unless necessary.</p><hr><h1>9. Network Interface Card — NIC</h1><p>NIC connects the VM to the Azure network.</p><pre><code class="language-text">VM
 ↓
NIC
 ↓
Subnet
 ↓
VNet</code></pre><p>NIC contains information such as:</p><ul><li><p>Private IP</p></li><li><p>Public IP association</p></li><li><p>NSG association</p></li><li><p>DNS settings</p></li></ul><hr><h1>10. NSG — Network Security Group</h1><p>NSG controls network traffic.</p><p>Example:</p><pre><code class="language-text">Internet
   ↓
NSG
   ↓
VM</code></pre><p>Example rules:</p><pre><code class="language-text">TCP 443 → Allow
TCP 80  → Allow
TCP 22  → Restricted</code></pre><p>Rules can control:</p><ul><li><p>Source</p></li><li><p>Destination</p></li><li><p>Port</p></li><li><p>Protocol</p></li><li><p>Allow/Deny</p></li><li><p>Priority</p></li></ul><hr><h1>11. VM Authentication</h1><h3>Linux VM</h3><p>Commonly uses:</p><pre><code class="language-text">SSH</code></pre><p>Example:</p><pre><code class="language-bash">ssh azureuser@&lt;private/public-ip&gt;</code></pre><h3>Windows VM</h3><p>Commonly uses:</p><pre><code class="language-text">RDP</code></pre><p>Default port:</p><pre><code class="language-text">3389</code></pre><h3>Security best practice</h3><p>Instead of exposing SSH/RDP publicly, consider:</p><ul><li><p>Azure Bastion</p></li><li><p>Private networking</p></li><li><p>VPN</p></li><li><p>Just-in-time access</p></li></ul><hr><h1>12. Azure Bastion</h1><p>Azure Bastion provides secure VM management through the Azure portal without requiring a public IP on the VM.</p><p>Concept:</p><pre><code class="language-text">Admin
  ↓
Azure Portal
  ↓
Azure Bastion
  ↓
Private IP
  ↓
VM</code></pre><p>Useful for reducing direct internet exposure of management ports.</p><hr><h1>13. VM Availability</h1><p>For production workloads, a single VM can become a single point of failure.</p><p>Azure provides mechanisms such as:</p><h3>Availability Sets</h3><p>Help distribute VMs across:</p><ul><li><p>Fault domains</p></li><li><p>Update domains</p></li></ul><p>Concept:</p><pre><code class="language-text">Availability Set
├── VM1
├── VM2
└── VM3</code></pre><h3>Availability Zones</h3><p>Physically separate datacenter locations within an Azure region.</p><pre><code class="language-text">Azure Region
│
├── Zone 1 → VM
├── Zone 2 → VM
└── Zone 3 → VM</code></pre><p>Useful for improving resilience against zone-level failures.</p><hr><h1>14. Virtual Machine Scale Sets — VMSS</h1><p>VM Scale Sets allow you to deploy and manage a group of VMs.</p><p>Useful for:</p><ul><li><p>Horizontal scaling</p></li><li><p>High availability</p></li><li><p>Auto-scaling</p></li><li><p>Large VM fleets</p></li></ul><pre><code class="language-text">Load Balancer
      ↓
 ┌────┼────┐
VM1  VM2   VM3</code></pre><p>If demand increases:</p><pre><code class="language-text">3 VMs → 5 VMs</code></pre><p>If demand decreases:</p><pre><code class="language-text">5 VMs → 2 VMs</code></pre><hr><h1>15. Autoscaling</h1><p>VMSS can automatically scale based on metrics such as:</p><ul><li><p>CPU</p></li><li><p>Memory/application metrics</p></li><li><p>Schedule</p></li><li><p>Custom metrics</p></li></ul><p>Example:</p><pre><code class="language-text">CPU &gt; 70%
     ↓
Scale Out
     ↓
3 VM → 5 VM</code></pre><p>Then:</p><pre><code class="language-text">CPU &lt; 30%
     ↓
Scale In
     ↓
5 VM → 3 VM</code></pre><hr><h1>16. Azure Load Balancer + VM</h1><p>For highly available applications:</p><pre><code class="language-text">             Internet
                ↓
        Azure Load Balancer
          ↓      ↓      ↓
        VM1     VM2    VM3</code></pre><p>Load Balancer distributes network traffic across VM instances.</p><p>For HTTP/HTTPS application-level routing, <strong>Application Gateway</strong> is another important Azure service.</p><hr><h1>17. VM Boot Diagnostics</h1><p>Boot diagnostics helps troubleshoot VM startup problems.</p><p>Can help identify:</p><ul><li><p>Boot failures</p></li><li><p>OS startup issues</p></li><li><p>Screenshots</p></li><li><p>Serial console information</p></li></ul><p>Useful when:</p><pre><code class="language-text">VM is running
BUT
OS/application isn't responding</code></pre><hr><h1>18. Azure Monitor for VM</h1><p>Azure Monitor can collect VM:</p><h3>Metrics</h3><ul><li><p>CPU</p></li><li><p>Disk</p></li><li><p>Network</p></li><li><p>Availability</p></li></ul><h3>Logs</h3><ul><li><p>OS logs</p></li><li><p>Application logs</p></li><li><p>Performance data</p></li></ul><p>Typical architecture:</p><pre><code class="language-text">VM
 ↓
Azure Monitor Agent
 ↓
Log Analytics Workspace
 ↓
Queries / Alerts / Dashboards</code></pre><hr><h1>19. Log Analytics + KQL</h1><p>Log Analytics Workspace stores/query logs.</p><p>KQL is commonly used to query them.</p><p>Example:</p><pre><code class="language-kusto">Heartbeat
| where TimeGenerated &gt; ago(1h)
| summarize count() by Computer</code></pre><p>Useful for SRE troubleshooting.</p><hr><h1>20. VM Alerts</h1><p>You can create alerts for conditions such as:</p><pre><code class="language-text">CPU &gt; 80%</code></pre><p>or:</p><pre><code class="language-text">VM Availability = Down</code></pre><p>Flow:</p><pre><code class="language-text">VM
 ↓
Azure Monitor
 ↓
Alert Rule
 ↓
Action Group
 ↓
Email / Notification / Automation</code></pre><hr><h1>21. VM Extensions</h1><p>VM Extensions allow you to perform post-deployment configuration or management tasks.</p><p>Examples:</p><ul><li><p>Custom Script Extension</p></li><li><p>Azure Monitor Agent</p></li><li><p>Dependency Agent</p></li><li><p>Desired State Configuration-related extensions</p></li></ul><p>Example:</p><pre><code class="language-text">Create VM
   ↓
VM Extension
   ↓
Install application
   ↓
Configure server</code></pre><p>This is useful for automation.</p><hr><h1>22. Azure VM Custom Script</h1><p>Example concept:</p><pre><code class="language-text">VM Creation
     ↓
Custom Script Extension
     ↓
Install Nginx
     ↓
Configure Nginx
     ↓
Start Service</code></pre><p>Useful in DevOps automation.</p><hr><h1>23. VM Backup</h1><p>Azure Backup can be used to protect VM workloads.</p><p>Concept:</p><pre><code class="language-text">VM
 ↓
Azure Backup
 ↓
Recovery Point
 ↓
Restore when required</code></pre><p>Useful for:</p><ul><li><p>Disaster recovery</p></li><li><p>Accidental deletion</p></li><li><p>Data recovery</p></li></ul><hr><h1>24. VM Snapshots</h1><p>A snapshot is a point-in-time copy of a disk.</p><p>Example:</p><pre><code class="language-text">OS Disk
   ↓
Snapshot
   ↓
Point-in-time copy</code></pre><p>Useful for:</p><ul><li><p>Backup-like workflows</p></li><li><p>Testing</p></li><li><p>Creating disks/images</p></li></ul><hr><h1>25. VM Images vs Snapshots</h1><p>Important interview difference:</p><p><strong>Snapshot</strong></p><ul><li><p>Point-in-time copy of a disk.</p></li></ul><p><strong>Image</strong></p><ul><li><p>Template used to create new VMs.</p></li></ul><pre><code class="language-text">Disk
 ↓
Snapshot
 → Copy of disk state

VM/Image
 ↓
Create new VM</code></pre><hr><h1>26. VM Power States</h1><p>Common concepts:</p><pre><code class="language-text">Running
Stopped
Stopped (deallocated)</code></pre><h3>Important</h3><p><strong>Deallocation</strong> releases compute resources and can stop compute billing, although attached resources such as disks/public IPs can still incur charges depending on configuration.</p><hr><h1>27. VM Resize</h1><p>You can change VM size to get more/less CPU and memory.</p><p>Example:</p><pre><code class="language-text">2 vCPU / 8 GB
      ↓
Resize
      ↓
4 vCPU / 16 GB</code></pre><p>Potential considerations:</p><ul><li><p>VM may need to restart.</p></li><li><p>Availability of desired size in the region/zone.</p></li><li><p>Application compatibility.</p></li></ul><hr><h1>28. Managed Identity</h1><p>A VM can use a <strong>Managed Identity</strong> to access Azure services without storing credentials.</p><p>Example:</p><pre><code class="language-text">VM
 ↓
Managed Identity
 ↓
Key Vault
 ↓
Secret</code></pre><p>Instead of:</p><pre><code class="language-text">VM
 ↓
Hard-coded password ❌</code></pre><p>This is a very important <strong>DevOps/SRE interview topic</strong>.</p><hr><h1>29. VM + Key Vault</h1><p>Recommended architecture:</p><pre><code class="language-text">Application on VM
       ↓
Managed Identity
       ↓
Azure Key Vault
       ↓
Secrets / Certificates</code></pre><p>Benefits:</p><ul><li><p>No hard-coded secrets</p></li><li><p>Centralized secret management</p></li><li><p>Azure RBAC-based access</p></li></ul><hr><h1>30. VM Tags</h1><p>Tags are key-value metadata.</p><p>Example:</p><pre><code class="language-text">Environment = Production
Application = Payment
Owner = DevOps
CostCenter = 1234</code></pre><p>Useful for:</p><ul><li><p>Cost management</p></li><li><p>Resource organization</p></li><li><p>Automation</p></li><li><p>Governance</p></li></ul><hr><h1>31. Azure Policy for VMs</h1><p>Azure Policy can enforce organizational rules.</p><p>Example:</p><pre><code class="language-text">Policy:
Only approved VM SKUs allowed</code></pre><p>or:</p><pre><code class="language-text">Policy:
All VMs must have Environment tag</code></pre><p>Useful for governance and compliance.</p><hr><h1>32. VM Troubleshooting Flow</h1><p>For an SRE interview, remember this sequence:</p><pre><code class="language-text">VM Issue
   ↓
1. VM Power State
   ↓
2. Boot Diagnostics
   ↓
3. CPU / Memory / Disk
   ↓
4. Network / NSG
   ↓
5. NIC / IP
   ↓
6. NSG Rules
   ↓
7. Route Table
   ↓
8. Application / Service
   ↓
9. Logs
   ↓
10. Azure Monitor</code></pre><h3>Example: Can't SSH to Linux VM</h3><p>Check:</p><pre><code class="language-text">VM running?
     ↓
Public/private connectivity?
     ↓
NSG allows TCP 22?
     ↓
Correct IP?
     ↓
Route?
     ↓
SSH service running?
     ↓
Credentials/key correct?</code></pre><hr><h1>33. Azure VM + Terraform</h1><p>For DevOps, you can provision VMs using Terraform.</p><p>Typical resources:</p><pre><code class="language-hcl">azurerm_resource_group
azurerm_virtual_network
azurerm_subnet
azurerm_network_security_group
azurerm_public_ip
azurerm_network_interface
azurerm_linux_virtual_machine</code></pre><p>Architecture:</p><pre><code class="language-text">Terraform
   ↓
Resource Group
   ↓
VNet → Subnet
   ↓
NSG
   ↓
NIC → Public IP
   ↓
Azure VM</code></pre><hr><h1>34. VM Deployment with Terraform — Interview Flow</h1><pre><code class="language-text">terraform init
       ↓
terraform plan
       ↓
terraform apply
       ↓
Azure Resources Created
       ↓
VM Running
       ↓
terraform state</code></pre><p>Terraform state tracks the resources it manages.</p><hr><h1>35. Important Azure VM Interview Questions</h1><h3>Q1. What is Azure VM?</h3><blockquote><p>Azure VM is an IaaS service that provides virtual servers where we control the operating system, applications, networking and disks.</p></blockquote><h3>Q2. Azure VM vs AKS?</h3><blockquote><p>VM provides a virtual server. AKS provides managed Kubernetes for running containerized applications.</p></blockquote><h3>Q3. How do you secure an Azure VM?</h3><blockquote><p>Use NSGs, private networking, Azure Bastion/VPN where appropriate, managed identities, Key Vault, least-privilege RBAC, patching and monitoring.</p></blockquote><h3>Q4. How do you make VMs highly available?</h3><blockquote><p>Use multiple VM instances with Availability Zones or Availability Sets as appropriate, combined with Load Balancer or Application Gateway.</p></blockquote><h3>Q5. How do you troubleshoot a VM?</h3><blockquote><p>Check power state, boot diagnostics, CPU/memory/disk, networking, NSG, routes, authentication, application services and Azure Monitor logs.</p></blockquote><h3>Q6. How do you automatically scale VMs?</h3><blockquote><p>Use Virtual Machine Scale Sets with autoscaling rules based on metrics or schedules.</p></blockquote><hr><h1>⭐ Azure VM — Final Memory Map</h1><pre><code class="language-text">                    AZURE VM
                       │
       ┌───────────────┼────────────────┐
       │               │                │
    Compute         Network           Storage
       │               │                │
    VM Size           VNet          Managed Disk
    VM Image          Subnet         OS Disk
    VMSS              NIC            Data Disk
                      NSG            Snapshot
       │               │
       └───────┬───────┘
               │
          Security
               │
      Entra ID / RBAC
      Managed Identity
          Key Vault
               │
          Monitoring
               │
      Azure Monitor
      Log Analytics
      Alerts
               │
        High Availability
               │
      Zones / VMSS / LB</code></pre><h3>🔥 If you're preparing for an SRE interview</h3><p>Focus especially on these <strong>10 Azure VM topics</strong>:</p><ol><li><p><strong>VM + NIC + VNet + Subnet</strong></p></li><li><p><strong>NSG and network troubleshooting</strong></p></li><li><p><strong>Managed Disks</strong></p></li><li><p><strong>VMSS + Autoscaling</strong></p></li><li><p><strong>Availability Zones</strong></p></li><li><p><strong>Load Balancer</strong></p></li><li><p><strong>Azure Monitor + Log Analytics</strong></p></li><li><p><strong>Managed Identity + Key Vault</strong></p></li><li><p><strong>VM Backup/Snapshot</strong></p></li><li><p><strong>Terraform VM provisioning</strong></p></li></ol></body></html><!--EndFragment-->
</body>
</html>