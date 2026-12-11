Here are 20 scenario-based DevOps interview questions with short, human-readable answers, covering Linux, AWS, Docker, Kubernetes (EKS), Jenkins, Terraform, Git, and CI/CD.

These are useful for practising real interview situations where the interviewer asks, “What would you do if…?”

### 1\. Linux and server troubleshooting

### Q1. The application is running, but users cannot access it. What will you do?

Answer:

* Check whether the application and service are running.

* Verify the port using `ss -tulnp` or `curl`.

* Check firewall, security groups, and network connectivity.

* Check application logs for errors.

* Verify the load balancer and DNS configuration.

### Q2. A Linux server's disk usage reaches 100%. How will you troubleshoot?

Answer:

* Check disk usage using `df -h`.

* Find large directories using `du -sh`.

* Check application logs and temporary files.

* Clean up only unnecessary files after verification.

* Extend the disk if required and configure monitoring alerts.

### Q3. A server's CPU usage is suddenly very high. What will you do?

Answer:

* Run `top` or `htop` to identify the process.

* Check application logs and system metrics.

* Investigate whether traffic or resource usage has increased.

* Restart a service only if justified and safe.

* Fix the root cause and monitor CPU usage.

### 2\. Docker scenarios

### Q4. A Docker container exits immediately after starting. How will you fix it?

Answer:

* Run `docker ps -a` to check its status.

* Check logs using `docker logs <container_id>`.

* Inspect the exit code and container configuration.

* Verify the command, environment variables, and dependencies.

* Fix the issue and restart the container.

### Q5. A Docker image works on your laptop but fails on the server. Why?

Answer:

* Check environment variables and configuration.

* Verify image versions and dependencies.

* Check port mappings and network settings.

* Verify file permissions and mounted volumes.

* Reproduce the issue using the same image and configuration.

### Q6. Your Docker image is too large. How will you reduce its size?

Answer:

* Use a smaller, appropriate base image.

* Apply multi-stage builds.

* Exclude unnecessary files using `.dockerignore`.

* Remove package caches and build dependencies from the final image.

* Avoid copying unnecessary files into the image.

### 3\. Kubernetes and AWS EKS

### Q7. A pod is stuck in `Pending` state. What will you check?

Answer:

* Run `kubectl describe pod <pod-name>`.

* Check whether sufficient CPU and memory are available.

* Verify node availability, taints, and scheduling rules.

* Check PersistentVolumeClaim and storage availability.

* Fix the reported scheduling issue.

### Q8. A pod is stuck in `CrashLoopBackOff`. How will you troubleshoot it?

Answer:

* Check logs using `kubectl logs <pod-name> --previous`.

* Run `kubectl describe pod <pod-name>`.

* Check environment variables, secrets, and application configuration.

* Verify startup commands and health probes.

* Fix the root cause and monitor the pod.

### Q9. Your Kubernetes pod is running, but the application is not accessible. What will you do?

Answer:

* Check pod status and application logs.

* Verify the container port and Kubernetes Service target port.

* Check Service selectors and endpoints.

* Verify Ingress, load balancer, and security group rules.

* Test connectivity from inside the cluster and outside it.

### Q10. Your EKS cluster is running, but new pods cannot be scheduled. What could be wrong?

Answer:

* Check pod events using `kubectl describe pod`.

* Verify whether worker nodes have sufficient resources.

* Check node group health and autoscaling configuration.

* Verify subnet IP availability and scheduling constraints.

* Resolve the issue and confirm the pods reach `Running` state.

### Q11. Your application suddenly returns HTTP 502 errors on AWS. How will you troubleshoot?

Answer:

* Check the load balancer target health.

* Verify the application and backend service are running.

* Check target ports, security groups, and network connectivity.

* Review application and load balancer logs.

* Fix the issue and verify the application using an HTTP request.

### 4\. Jenkins and CI/CD

### Q12. Your Jenkins pipeline fails during the build stage. What will you do?

Answer:

* Check the Jenkins console output.

* Identify the exact failed stage and error.

* Verify dependencies, credentials, and build commands.

* Reproduce and fix the issue.

* Run the pipeline again and verify the build succeeds.

### Q13. The pipeline succeeds, but the new application version is not deployed. Why?

Answer:

* Check whether the deployment stage actually executed.

* Verify the image tag and registry.

* Check deployment credentials and permissions.

* Verify Kubernetes rollout status and deployment events.

* Confirm the running pods use the expected image.

### Q14. A developer pushes faulty code, and the deployment breaks production. What will you do?

Answer:

* Assess the impact and notify the responsible team.

* Roll back to the last known-good version if appropriate.

* Verify application health after rollback.

* Investigate the failed deployment and test a fix.

* Improve pipeline checks to prevent recurrence.

### 5\. AWS ECR, IAM and Terraform

### Q15. Your application cannot pull a Docker image from AWS ECR. What will you check?

Answer:

* Verify the ECR repository and image tag.

* Check the node or workload IAM permissions required to pull images.

* Verify the AWS account, region, and repository URL.

* Check network access to ECR and its required endpoints.

* Review pod events and retry after fixing the issue.

### Q16. An EC2 instance cannot connect to another EC2 instance. What will you check?

Answer:

* Check security group inbound and outbound rules.

* Verify subnet routes, network ACLs, and network connectivity.

* Check the destination service and listening port.

* Verify host firewall rules.

* Test connectivity using tools such as `nc` or `curl`.

### Q17. Your Terraform apply fails halfway through. What will you do?

Answer:

* Read the error message and identify the failed resource.

* Check Terraform state and the actual AWS resource status.

* Verify credentials, permissions, quotas, and configuration.

* Run `terraform plan` to understand the remaining changes.

* Apply again only after confirming it is safe; never delete state blindly.

### Q18. Two engineers run Terraform changes on the same infrastructure. How do you prevent conflicts?

Answer:

* Use a shared remote state backend.

* Enable state locking where supported.

* Review plans through code review and CI/CD.

* Avoid simultaneous applies against the same state.

* Restrict infrastructure permissions appropriately.

### 6\. Git, monitoring and incident response

### Q19. Two developers make changes to the same file and a Git merge conflict occurs. What will you do?

Answer:

* Identify the conflicting files using `git status`.

* Review both changes and resolve the conflict.

* Test the merged code.

* Stage and commit the resolved files.

* Push the changes and verify the CI pipeline.

### Q20. CPU and memory alerts fire in production. What will you do first?

Answer:

* Check dashboards and confirm the impact.

* Identify affected services, hosts, or pods.

* Review logs, recent deployments, and traffic changes.

* Mitigate the issue safely, such as scaling if appropriate.

* Monitor recovery and document the root cause.

### Practice like a real DevOps interview

I'll ask one question at a time. You answer in your own words, and I'll correct your answer and give you a better interview-ready version.

Question 1 · Kubernetes / Troubleshooting

Your application is running inside a Kubernetes pod, but users are getting a connection timeout. What steps will you take to troubleshoot the issue?

Try answering in 4–5 bullet points, as if you are speaking to an interviewer.

Submit my answer
