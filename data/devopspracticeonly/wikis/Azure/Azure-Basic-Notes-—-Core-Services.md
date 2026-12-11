# Azure Basic Notes — Core Services

Here is a **very basic, easy-to-revise version** of the Azure services corresponding to the AWS services you listed.

---

## 1. Azure Virtual Machine (AWS EC2)

**What is it?**

* A virtual server running in Azure.
* Can run **Linux or Windows**.
* You choose CPU, RAM, disk, OS, networking, etc.

**Used for:**

* Hosting applications
* Web servers
* Jenkins
* Custom software

**Basic flow:**

```text
User → Internet → Azure VM → Application
```

**Remember:**
`EC2 = Azure VM`

---

## 2. Azure Blob Storage (AWS S3)

**What is it?**

* Object storage service.
* Used to store files/data.

**Can store:**

* Images
* Videos
* Backups
* Logs
* Documents
* Application files

**Structure:**

```text
Storage Account
      ↓
  Container
      ↓
    Blob/File
```

**Remember:**
`S3 = Azure Blob Storage`

---

## 3. Azure Functions (AWS Lambda)

**What is it?**

* Serverless compute service.
* Run code without managing a server.

**Example:**

```text
File uploaded
      ↓
Azure Function
      ↓
Process file
```

**Triggers:**

* HTTP request
* Timer
* Storage event
* Queue/message

**Remember:**
`Lambda = Azure Functions`

---

# 4. Azure Virtual Network / VNet (AWS VPC)

**What is it?**

* Private network for Azure resources.
* Similar to AWS VPC.

**Contains:**

* Subnets
* IP addresses
* Route tables
* Network Security Groups

Example:

```text
VNet: 10.0.0.0/16
       |
       ├── Web Subnet
       |
       ├── App Subnet
       |
       └── DB Subnet
```

**Remember:**
`VPC = Azure VNet`

---

## 5. Azure Kubernetes Service / AKS (AWS EKS)

**What is it?**

* Managed Kubernetes service.
* Used to run containerized applications.

Example:

```text
Docker Image
     ↓
    AKS
     ↓
 ┌───┼───┐
Pod Pod Pod
```

**Used for:**

* Microservices
* Containerized applications
* High availability
* Auto-scaling

**Remember:**
`EKS = AKS`

---

# 6. Azure Monitor (AWS CloudWatch)

**What is it?**

* Azure's monitoring service.
* Helps monitor applications and Azure resources.

**Can monitor:**

* VM CPU
* Memory
* Application performance
* Availability
* Errors
* Metrics
* Logs

Example:

```text
VM / AKS / App
      ↓
Azure Monitor
      ↓
Metrics + Logs + Alerts
```

**Remember:**
`CloudWatch = Azure Monitor`

---

# 7. Azure Activity Log (AWS CloudTrail)

**What is it?**

* Records activities/operations performed on Azure resources.
* Useful for auditing and troubleshooting.

Example:

```text
User
 ↓
Delete VM
 ↓
Azure Activity Log
 ↓
Records the operation
```

You can investigate:

* **Who** performed an operation
* **What** operation was performed
* **When** it happened
* Which resource was affected

**Remember:**
`CloudTrail ≈ Azure Activity Log`

### Easy difference

```text
Azure Monitor
→ "How is my application/resource performing?"

Activity Log
→ "Who did what to my Azure resources?"
```

---

# 8. Microsoft Entra ID + Azure RBAC (AWS IAM)

### Microsoft Entra ID

Formerly called **Azure Active Directory (Azure AD)**.

Used for:

* Users
* Groups
* Authentication
* Applications
* Service identities

Example:

```text
User
 ↓
Entra ID
 ↓
Authentication
 ↓
Azure
```

### Azure RBAC

RBAC = **Role-Based Access Control**

Controls **what a user/service is allowed to do**.

Example:

```text
Rohit
 ↓
Contributor Role
 ↓
Resource Group
 ↓
Can manage resources
```

Common roles:

* Reader
* Contributor
* Owner

### Remember:

```text
AWS IAM
   ≈
Entra ID + Azure RBAC
```

---

# 9. Azure SQL Database (AWS RDS)

**What is it?**

* Fully managed relational database service.
* Based on Microsoft SQL Server.

Azure handles many infrastructure tasks such as:

* Patching
* Backups
* High availability
* Infrastructure management

Example:

```text
Application
     ↓
Azure SQL Database
     ↓
Tables / Data
```

**Remember:**

```text
AWS RDS
   ↓
Azure SQL Database
```

But note: **RDS supports multiple database engines**, while Azure has separate managed database services for different engines, such as Azure Database for PostgreSQL.

---

# ⭐ One-Page AWS → Azure Memory Sheet

```text
AWS                    AZURE
────────────────────────────────────
EC2             →      Azure VM

S3              →      Blob Storage

Lambda          →      Azure Functions

VPC             →      Azure VNet

EKS             →      AKS

CloudWatch      →      Azure Monitor

CloudTrail      →      Activity Log

IAM             →      Entra ID + RBAC

RDS             →      Azure SQL /
                         Azure Database services
```

## 🎯 For DevOps/SRE, remember this flow

```text
                    AZURE
                      │
       ┌──────────────┼──────────────┐
       │              │              │
    Compute        Network        Storage
       │              │              │
      VM             VNet        Blob Storage
      AKS           Subnet
   Functions          NSG
       │
       └──────────────┐
                      │
                  Application
                      │
          ┌───────────┼───────────┐
          │           │           │
       Database    Monitoring   Security
          │           │           │
      Azure SQL   Monitor      Entra ID
                              + RBAC
                               + Key Vault
```

### Interview shortcut

If interviewer asks **"You have AWS experience; what are the Azure equivalents?"**, you can quickly say:

> **EC2 is Azure VM, S3 is Blob Storage, Lambda is Azure Functions, VPC is VNet, EKS is AKS, CloudWatch is Azure Monitor, CloudTrail is Activity Log, IAM maps mainly to Entra ID and Azure RBAC, and RDS maps to Azure's managed database services such as Azure SQL Database.**
