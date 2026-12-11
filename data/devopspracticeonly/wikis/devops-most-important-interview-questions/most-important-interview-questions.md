<html>
<body>
<!--StartFragment--><html><head></head><body><p>Understood. You want step-by-step explanations in simple English, so you can read, understand, and explain every step confidently in a DevOps interview—not just memorize short answers.</p><p>I'll explain each question using this format: What it is → How it works → Real-time example → Interview answer.</p><h1>DevOps Interview Preparation — Step-by-Step Guide</h1><h2>1. Write a real-time Jenkinsfile for Terraform</h2><h3>What is the purpose?</h3><p>In a real project, developers change infrastructure code, such as Terraform code for creating EC2 instances, VPCs, or security groups.</p><p>Instead of running Terraform commands manually, we use Jenkins to automate the process.</p><h3>Step 1: Understand the workflow</h3><p>1. Developer pushes code to Git</p><p>2. Jenkins downloads the code</p><p>3. Terraform Init and Validate</p><p>4. Terraform Plan</p><p>5. Manual approval</p><p>6. Terraform Apply → AWS resources updated</p><h3>Step 2: Jenkinsfile</h3><p>groovy</p><pre><code>pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/user/terraform.git'
            }
        }

        stage('Init') {
            steps {
                sh 'terraform init'
            }
        }

        stage('Validate') {
            steps {
                sh 'terraform validate'
            }
        }

        stage('Plan') {
            steps {
                sh 'terraform plan -out=tfplan'
            }
        }

        stage('Approval') {
            steps {
                input message: 'Approve deployment?'
            }
        }

        stage('Apply') {
            steps {
                sh 'terraform apply -auto-approve tfplan'
            }
        }
    }
}</code></pre><h3>Step 3: Understand each stage</h3><p>1. Checkout</p><p>groovy</p><pre><code>git branch: 'main',
    url: 'https://github.com/user/terraform.git'</code></pre><p>Jenkins downloads Terraform files from GitHub. These files contain the infrastructure configuration.</p><p>2. Init</p><p>groovy</p><pre><code>sh 'terraform init'</code></pre><p>Terraform downloads the required providers, such as the AWS provider, and initializes the backend.</p><p>3. Validate</p><p>groovy</p><pre><code>sh 'terraform validate'</code></pre><p>Terraform checks whether the configuration is written correctly. It does not confirm that the infrastructure will work at runtime.</p><p>4. Plan</p><p>groovy</p><pre><code>sh 'terraform plan -out=tfplan'</code></pre><p>Terraform calculates what resources need to be created, changed, or deleted. It saves the plan to a file called <code inline="">tfplan</code>.</p><p>5. Approval</p><p>groovy</p><pre><code>input message: 'Approve deployment?'</code></pre><p>Jenkins pauses and waits for an authorized person to approve the deployment.</p><p>6. Apply</p><p>groovy</p><pre><code>sh 'terraform apply -auto-approve tfplan'</code></pre><p>Terraform applies the saved plan and makes the approved infrastructure changes.</p><h3>Real-time example</h3><p>Suppose a developer adds an EC2 instance to <code inline="">main.tf</code>.</p><ol><li><p>The developer pushes the change to GitHub.</p></li><li><p>Jenkins starts the pipeline.</p></li><li><p>Terraform checks the code and prepares a plan.</p></li><li><p>The team reviews the plan.</p></li><li><p>After approval, Terraform creates the EC2 instance in AWS.</p></li></ol><p>Interview answer:</p><p>"In my project, we use Jenkins to automate Terraform deployments. Jenkins checks out the code, runs init and validate, generates a Terraform plan, and waits for approval. After approval, it applies the changes to AWS. This reduces manual work and helps us control infrastructure changes."</p><h2>2. How would you set up a three-tier architecture?</h2><h3>What is a three-tier architecture?</h3><p>A three-tier architecture separates an application into three parts:</p><ul><li><p>Web tier: Receives requests from users.</p></li><li><p>Application tier: Processes the requests.</p></li><li><p>Database tier: Stores application data.</p></li></ul><p>This separation improves security and makes the application easier to manage.</p><h3>Step 1: Create a VPC</h3><p>Create an AWS VPC to keep the application's network resources together.</p><p>For high availability, use two Availability Zones.</p><h3>Step 2: Create subnets</h3><p>A subnet is a smaller network inside a VPC.</p><p>Example:</p>
Subnet | Resources | Purpose
-- | -- | --
Public subnet | Application Load Balancer | Receives internet traffic
Private application subnet | EC2 or EKS pods | Runs the application
Private database subnet | Amazon RDS | Stores application data

<p>Repeat the required subnets across two Availability Zones for better availability.</p><h3>Step 3: Configure the web tier</h3><p>Create an Application Load Balancer (ALB) in the public subnets.</p><p>Users send requests to the ALB over HTTPS. The ALB forwards requests to healthy application targets.</p><h3>Step 4: Configure the application tier</h3><p>Deploy the application on EC2 instances or EKS pods in private subnets.</p><p>Configure an Auto Scaling Group or Kubernetes scaling, depending on the platform, to handle changes in traffic.</p><h3>Step 5: Configure the database tier</h3><p>Create an RDS database in private database subnets.</p><p>Allow database traffic only from the application tier, using security groups. Do not expose the database directly to the internet.</p><h3>Step 6: Add monitoring and backups</h3><p>Use CloudWatch to monitor AWS resources, configure alarms, and enable appropriate database backups.</p><h3>How does a request flow?</h3><p>User / Browser</p><p>ALB — Public subnet</p><p>Application — Private subnet</p><p>RDS — Private database subnet</p><p>Real-time example: A user logs into an online shopping website. The ALB receives the request, the application checks the user's details, and RDS retrieves the required information.</p><p>Interview answer:</p><p>"I would create a VPC across two Availability Zones, with public subnets for the load balancer, private subnets for the application, and private database subnets for RDS. I would configure security groups between the tiers, enable scaling and monitoring, and keep the database private."</p><h2>3. What real-time issues have you faced?</h2><p>In interviews, explain the issue using four points:</p><ol><li><p>What happened?</p></li><li><p>What did you check?</p></li><li><p>How did you fix it?</p></li><li><p>How did you verify the fix?</p></li></ol><h3>Issue A: High CPU utilization</h3><p>What happened?</p><p>CPU utilization on a production EC2 instance increased above 90%, and the application became slow.</p><p>Step 1 — Check monitoring</p><p>Open CloudWatch and check CPU utilization over the affected period.</p><p>Step 2 — Connect to the server</p><p>Use SSH or AWS Systems Manager Session Manager, depending on your access method.</p><p>Run:</p><p>Bash</p><pre><code>top</code></pre><p>This shows processes using CPU and memory.</p><p>Step 3 — Identify the cause</p><p>Check whether a process is consuming too much CPU. Also check application logs and recent deployments.</p><p>Step 4 — Fix the issue</p><p>Depending on the cause, restart a failed application process, fix the application issue, or scale the service if more capacity is needed.</p><p>Step 5 — Verify</p><p>Check CloudWatch again and confirm that CPU utilization and application response times return to normal.</p><h3>Issue B: Kubernetes pod keeps restarting</h3><p>What happened?</p><p>A pod repeatedly restarts, and the application becomes unavailable.</p><p>Step 1 — Check pod status</p><p>Bash</p><pre><code>kubectl get pods</code></pre><p>Look for <code inline="">CrashLoopBackOff</code> or other error states.</p><p>Step 2 — Check logs</p><p>Bash</p><pre><code>kubectl logs &lt;pod-name&gt; --previous</code></pre><p>The <code inline="">--previous</code> option shows logs from the last terminated container, when available.</p><p>Step 3 — Check events</p><p>Bash</p><pre><code>kubectl describe pod &lt;pod-name&gt;</code></pre><p>Look for errors related to probes, configuration, image startup, or resource limits.</p><p>Step 4 — Fix the actual cause</p><p>For example, correct a missing environment variable, fix the application startup error, or adjust an incorrect probe configuration.</p><p>Step 5 — Verify</p><p>Bash</p><pre><code>kubectl get pods
kubectl logs &lt;pod-name&gt;</code></pre><p>Confirm the pod becomes ready and the application works.</p><h3>Issue C: Jenkins pipeline failure</h3><p>What happened?</p><p>A pipeline failed during deployment.</p><p>Step 1: Open the failed Jenkins build.</p><p>Step 2: Check the console output and identify the stage that failed.</p><p>Step 3: Check the error. It might be related to credentials, a syntax error, a failed test, or a deployment issue.</p><p>Step 4: Fix the cause and rerun the pipeline after checking the changes.</p><p>Step 5: Verify that deployment succeeded and the application is healthy.</p><p>Interview tip: These are common production scenarios. Choose the ones you have actually handled and explain your own actions honestly.</p><h2>4. What is the biggest challenge you faced in your career?</h2><p>Interviewers want to understand how you handle pressure, solve problems, and communicate with your team.</p><p>Use this example as a structure and adjust it to match a real incident from your experience.</p><h3>Example: Production deployment failure</h3><p>Step 1 — Situation</p><p>"During a production deployment, the application became unavailable after a new release."</p><p>Step 2 — Investigation</p><p>"I checked the Jenkins pipeline output, Kubernetes pod status, and application logs to identify where the failure occurred."</p><p>Step 3 — Root cause</p><p>"For example, if the logs show that the application cannot start because a required configuration value is missing, I verify that configuration and check the deployment changes."</p><p>Step 4 — Resolution</p><p>"I correct the configuration through the normal change process and redeploy. If the service needs to be restored urgently, I follow the team's rollback process."</p><p>Step 5 — Verification</p><p>"I check pod readiness, application logs, monitoring dashboards, and the application's response to confirm that the service is working."</p><p>Step 6 — Prevention</p><p>"I document the cause and suggest adding configuration checks and deployment health checks to catch similar problems earlier."</p><p>Interview answer:</p><p>"One major challenge was troubleshooting a production deployment issue. I checked the pipeline output, pod status, and application logs to identify the root cause. After fixing the issue, I verified application health and monitored the service. It taught me the importance of systematic troubleshooting and proper deployment checks."</p><h2>5. How would you design a Terraform module?</h2><h3>What is a Terraform module?</h3><p>A Terraform module is a group of Terraform files that manage related infrastructure resources. It lets us reuse the same code instead of writing everything again for every environment.</p><h3>Step 1: Identify what needs to be reused</h3><p>For example, create separate modules for:</p><ul><li><p>VPC</p></li><li><p>EC2</p></li><li><p>Security groups</p></li><li><p>RDS</p></li></ul><h3>Step 2: Create the folder structure</h3><pre><code>terraform-project/
├── main.tf
├── variables.tf
├── outputs.tf
├── modules/
│   ├── vpc/
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   └── outputs.tf
│   └── ec2/
│       ├── main.tf
│       ├── variables.tf
│       └── outputs.tf
└── environments/
    ├── dev.tfvars
    ├── test.tfvars
    └── prod.tfvars</code></pre><h3>Step 3: Write the module code</h3><p>Inside <code inline="">modules/ec2/main.tf</code>:</p><p>hcl</p><pre><code>resource "aws_instance" "app" {
  ami           = var.ami_id
  instance_type = var.instance_type

  tags = {
    Name = var.server_name
  }
}</code></pre><p>Inside <code inline="">modules/ec2/variables.tf</code>:</p><p>hcl</p><pre><code>variable "ami_id" {
  type = string
}

variable "instance_type" {
  type = string
}

variable "server_name" {
  type = string
}</code></pre><p>The variables let us change the AMI, instance type, and server name without rewriting the module.</p><h3>Step 4: Call the module</h3><p>In the root <code inline="">main.tf</code>:</p><p>hcl</p><pre><code>module "app_server" {
  source        = "./modules/ec2"
  ami_id        = var.ami_id
  instance_type = var.instance_type
  server_name   = var.server_name
}</code></pre><p>Define the root variables and their values in the relevant environment's <code inline="">.tfvars</code> file.</p><h3>Step 5: Use the module in each environment</h3><p>For example:</p><p>Bash</p><pre><code>terraform init
terraform plan -var-file=environments/dev.tfvars</code></pre><p>For production, use the production variables and the correct production backend or state configuration.</p><h3>Step 6: Manage state safely</h3><p>Use a remote backend such as S3, with state locking supported by the chosen backend. Keep environment states separate so that a Dev operation does not accidentally change Production.</p><p>Interview answer:</p><p>"I design reusable Terraform modules for resources such as VPC, EC2, and security groups. I use variables for configurable values and outputs to share resource details with other modules. I call these modules from the root configuration and maintain separate state and variables for each environment."</p><h2>6. Explain the end-to-end process of creating a Kubernetes pod</h2><p>First, understand the main components:</p><ul><li><p>API server: Receives Kubernetes requests.</p></li><li><p>etcd: Stores Kubernetes cluster data.</p></li><li><p>Scheduler: Selects a worker node for a pod.</p></li><li><p>Kubelet: Makes sure the pod runs on its assigned node.</p></li><li><p>Container runtime: Runs the container.</p></li><li><p>Service: Provides a stable way to reach eligible pods.</p></li></ul><h3>Step 1: Write a Deployment YAML file</h3><p>A Deployment is usually preferred over creating a standalone Pod because it helps keep the required number of replicas running.</p><p>YAML</p><pre><code>apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx-app
spec:
  replicas: 2
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
        - name: nginx
          image: nginx:stable
          ports:
            - containerPort: 80</code></pre><p>This file asks Kubernetes to run two replicas of an NGINX application.</p><h3>Step 2: Apply the YAML</h3><p>Bash</p><pre><code>kubectl apply -f deployment.yaml</code></pre><p>The request goes to the Kubernetes API server.</p><h3>Step 3: Validate and save the desired state</h3><p>The API server checks the request. The desired state is saved in etcd.</p><p>The desired state means what you want Kubernetes to maintain—for example, two replicas.</p><h3>Step 4: Scheduler selects a node</h3><p>The scheduler looks for a suitable worker node based on available resources and scheduling rules.</p><p>It assigns each pending pod to a suitable node.</p><h3>Step 5: Kubelet starts the pod</h3><p>The kubelet on the selected node notices the assigned pod and asks the container runtime to start it.</p><p>The runtime downloads the image if needed and starts the container.</p><h3>Step 6: Check whether the pod is ready</h3><p>Run:</p><p>Bash</p><pre><code>kubectl get pods</code></pre><p>To inspect a pod:</p><p>Bash</p><pre><code>kubectl describe pod &lt;pod-name&gt;</code></pre><p>If the image cannot be downloaded, you may see <code inline="">ImagePullBackOff</code>. If the container repeatedly exits, you may see <code inline="">CrashLoopBackOff</code>.</p><h3>Step 7: Expose the application</h3><p>Create a Kubernetes Service to provide a stable endpoint and send traffic to eligible pods.</p><p>For example, a <code inline="">ClusterIP</code> Service makes the application reachable inside the cluster. An Ingress or load balancer can provide access from outside, when configured.</p><p>Interview answer:</p><p>"First, I write a Deployment YAML and apply it using kubectl. The API server validates the request and stores the desired state in etcd. The scheduler selects a node, and the kubelet asks the container runtime to start the container. Once the pod is ready, a Service can route traffic to it."</p><h2>7. Kubernetes 503, 504, and 404 errors</h2><p>The first thing to remember is that an HTTP error may come from the application, Ingress controller, or load balancer. I would identify which component returned the error before changing anything.</p><h3>A. 503 — Service Unavailable</h3><p>Meaning: The service cannot handle the request.</p><p>Common example: All application pods are unready, so the Ingress controller has no healthy backend to send traffic to.</p><p>Step 1 — Check the pods</p><p>Bash</p><pre><code>kubectl get pods -o wide</code></pre><p>Look for pods that are not <code inline="">Running</code> or not ready.</p><p>Step 2 — Check the Service</p><p>Bash</p><pre><code>kubectl get svc
kubectl get endpoints &lt;service-name&gt;</code></pre><p>If the Service has no ready endpoints, check its selector and pod labels, and find out why the pods are not ready.</p><p>Step 3 — Check logs and events</p><p>Bash</p><pre><code>kubectl logs &lt;pod-name&gt;
kubectl describe pod &lt;pod-name&gt;</code></pre><p>Look for startup errors, failed health checks, or resource problems.</p><p>Step 4 — Fix and verify</p><p>Fix the actual cause, wait for the pods to become ready, and test the request again.</p><p>Interview answer: "For a 503, I check pod readiness, Service endpoints, and load balancer health. I identify why there are no healthy backends, fix that issue, and verify the application response."</p><h3>B. 504 — Gateway Timeout</h3><p>Meaning: A gateway or proxy did not receive a response from its backend within the allowed time.</p><p>Common example: The application is slow because a database query is taking too long.</p><p>Step 1 — Confirm where the timeout occurs</p><p>Check the response and logs from the load balancer, Ingress controller, and application.</p><p>Step 2 — Check pod health and logs</p><p>Bash</p><pre><code>kubectl get pods
kubectl logs &lt;pod-name&gt;</code></pre><p>Look for slow requests, stuck processes, or application errors.</p><p>Step 3 — Check dependencies</p><p>Check database response time, network connectivity, and connections between the application and its dependencies.</p><p>Step 4 — Fix the cause</p><p>Optimize the slow query, fix the network problem, or correct an unsuitable timeout setting when appropriate.</p><p>Step 5 — Verify</p><p>Repeat the request and confirm that it finishes within the expected time.</p><p>Interview answer: "For a 504, I check the gateway and application logs, then investigate slow requests, database delays, and network issues. I fix the root cause and test the response time again."</p><h3>C. 404 — Not Found</h3><p>Meaning: The requested URL or resource was not found. The error might come from the application or from a routing component.</p><p>Common example: A user requests <code inline="">/api/orders</code>, but the Ingress rule points to the wrong path or the application does not have that route.</p><p>Step 1 — Check the URL</p><p>Confirm the requested path and HTTP method.</p><p>Step 2 — Check Ingress rules</p><p>Bash</p><pre><code>kubectl get ingress
kubectl describe ingress &lt;ingress-name&gt;</code></pre><p>Check whether the host and path point to the intended Service.</p><p>Step 3 — Check the Service and application</p><p>Bash</p><pre><code>kubectl get svc
kubectl logs &lt;pod-name&gt;</code></pre><p>Confirm that the request reaches the correct application and that the route exists.</p><p>Step 4 — Fix and verify</p><p>Correct the URL, route, or Ingress path rule as needed, then send the request again.</p><p>Interview answer: "For a 404, I check the URL, Ingress host and path rules, Service mapping, and application routes. I correct the wrong path or missing route and test the request again."</p><h2>How to answer troubleshooting questions in an interview</h2><p>Remember this simple sequence:</p><p>1. Identify</p><p>Find which service or component is failing.</p><p>2. Investigate</p><p>Check logs, metrics, events, and configuration.</p><p>3. Fix</p><p>Correct the root cause or follow the rollback process.</p><p>4. Verify</p><p>Confirm the service is healthy and the issue is resolved.</p><p>This is the level of explanation you should study: understand each step first, then practice speaking the interview answer in your own words.</p></body></html><!--EndFragment-->
</body>
</html>