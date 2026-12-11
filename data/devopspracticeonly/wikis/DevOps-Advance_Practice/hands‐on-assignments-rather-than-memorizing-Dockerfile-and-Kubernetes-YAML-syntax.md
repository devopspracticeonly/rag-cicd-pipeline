<html>
<body>
<!--StartFragment--><div><div></div><div><div><p><span>I recommend learning this through </span><span><span><strong>hands-on assignments rather than memorizing Dockerfile and Kubernetes YAML syntax</strong></span></span><span>.</span></p><p><span>Your main challenge is not writing the commands. It is understanding:</span></p><ul><li><div><div><p><span>Why do we write each line?</span></p></div></div></li><li><div><div><p><span>What happens if we remove or change a line?</span></p></div></div></li><li><div><div><p><span>Which values must match between different files?</span></p></div></div></li><li><div><div><p><span>How do we write these files from a blank page without referring to examples?</span></p></div></div></li></ul><p><span>We will approach this like a real DevOps project. I'll give you practical tasks, requirements, hints, and validation commands. You will write the files yourself, test them, and gradually move to more advanced scenarios.</span></p><h1><span><strong>Docker + Kubernetes hands-on practice plan</strong></span></h1><div><h1><span><strong>Your learning roadmap</strong></span></h1><ol><li><div><div><p><span><span><strong>Level 1 – Dockerfile fundamentals</strong></span></span></p><p><span>Understand FROM, WORKDIR, COPY, RUN, EXPOSE, CMD and ENTRYPOINT.</span></p></div></div></li><li><div><div><p><span><span><strong>Level 2 – Multi-stage Docker builds</strong></span></span></p><p><span>Build Java and Python applications using separate build and runtime stages.</span></p></div></div></li><li><div><div><p><span><span><strong>Level 3 – Kubernetes Deployment</strong></span></span></p><p><span>Write Deployment YAML from scratch, understand labels, selectors, replicas and containers.</span></p></div></div></li><li><div><div><p><span><span><strong>Level 4 – Kubernetes Service</strong></span></span></p><p><span>Connect Services to Pods and understand ClusterIP, NodePort and LoadBalancer.</span></p></div></div></li><li><div><div><p><span><span><strong>Level 5 – Complete application deployment</strong></span></span></p><p><span>Build image → Deploy Pods → Expose Service → Access application.</span></p></div></div></li><li><div><div><p><span><span><strong>Level 6 – Real-world troubleshooting</strong></span></span></p><p><span>Break configurations intentionally and troubleshoot failures.</span></p></div></div></li></ol></div><h1><span><strong>Part 1. Understand the logic before writing files</strong></span></h1><p><span>First, remember the purpose of each Dockerfile instruction.</span></p><h2><span><strong>A. Dockerfile cheat sheet</strong></span></h2><div><div>
Instruction | Why do we use it?
-- | --
FROM | Selects the base image
WORKDIR | Sets the working directory
COPY | Copies files into the image
RUN | Executes commands while building the image
EXPOSE | Documents the application's listening port
USER | Specifies the user that runs the application
ENTRYPOINT | Defines the main executable
CMD | Provides default arguments or command
ENV | Sets environment variables

</div></div><p><span>Use this rule:</span></p><p><span><span><strong>Day 1:</strong></span></span><span> Learn with reference.</span></p><p><span><span><strong>Day 2:</strong></span></span><span> Write without reference.</span></p><p><span><span><strong>Day 3:</strong></span></span><span> Write without reference and introduce mistakes.</span></p><p><span><span><strong>Day 4:</strong></span></span><span> Explain each line verbally as if you are in an interview.</span></p><p><span><span><strong>Day 5:</strong></span></span><span> Complete the same exercise with a different application and different ports.</span></p><h1><span><strong>Let's start your first practical test</strong></span></h1><p><span>I want you to write the files yourself rather than simply read my answers.</span></p><div><h2><span><strong>Assignment 1 – Write a Dockerfile</strong></span></h2><div>Beginner level</div><p><span><span><strong>Choose your challenge</strong></span></span></p><div><div><label><div></div>Python application Dockerfile</label></div><div><label><div></div>Java Maven multi-stage Dockerfile</label></div><div><label><div></div>Kubernetes Deployment YAML</label></div><div><label><div></div>Kubernetes Service YAML</label></div></div><div></div><p><span><span><strong>Requirements:</strong></span></span></p><ul><li><div><div><p><span>Base image: Python 3.12 slim</span></p></div></div></li><li><div><div><p><span>Working directory: </span><code><span>/app</span></code></p></div></div></li><li><div><div><p><span>Copy requirements.txt</span></p></div></div></li><li><div><div><p><span>Install dependencies</span></p></div></div></li><li><div><div><p><span>Copy application code</span></p></div></div></li><li><div><div><p><span>Expose port 5000</span></p></div></div></li><li><div><div><p><span>Start </span><code><span>app.py</span></code></p></div></div></li></ul><p><span><span><strong>Write your complete file here:</strong></span></span></p><div><textarea></textarea></div>Submit my assignment for review</div><p><span>I'll review your file like a technical interviewer: syntax, indentation, logic, missing fields, and why each line is required.</span></p><p><span><span><strong>My goal is that after completing these activities, you should be able to write Dockerfiles, Deployment YAML and Service YAML from a blank page without memorizing or copying examples.</strong></span></span></p></div></div></div><div></div><!--EndFragment-->
</body>
</html>I recommend learning this through **hands-on assignments rather than memorizing Dockerfile and Kubernetes YAML syntax**.

Your main challenge is not writing the commands. It is understanding:

- Why do we write each line?
- What happens if we remove or change a line?
- Which values must match between different files?
- How do we write these files from a blank page without referring to examples?

We will approach this like a real DevOps project. I'll give you practical tasks, requirements, hints, and validation commands. You will write the files yourself, test them, and gradually move to more advanced scenarios.

# **Docker + Kubernetes hands-on practice plan**

# **Your learning roadmap**

1. **Level 1 – Dockerfile fundamentals**

   Understand FROM, WORKDIR, COPY, RUN, EXPOSE, CMD and ENTRYPOINT.
2. **Level 2 – Multi-stage Docker builds**

   Build Java and Python applications using separate build and runtime stages.
3. **Level 3 – Kubernetes Deployment**

   Write Deployment YAML from scratch, understand labels, selectors, replicas and containers.
4. **Level 4 – Kubernetes Service**

   Connect Services to Pods and understand ClusterIP, NodePort and LoadBalancer.
5. **Level 5 – Complete application deployment**

   Build image → Deploy Pods → Expose Service → Access application.
6. **Level 6 – Real-world troubleshooting**

   Break configurations intentionally and troubleshoot failures.

# **Part 1. Understand the logic before writing files**

First, remember the purpose of each Dockerfile instruction.

## **A. Dockerfile cheat sheet**

| Instruction  | Why do we use it?                            |
| ------------ | -------------------------------------------- |
| `FROM`       | Selects the base image                       |
| `WORKDIR`    | Sets the working directory                   |
| `COPY`       | Copies files into the image                  |
| `RUN`        | Executes commands while building the image   |
| `EXPOSE`     | Documents the application's listening port   |
| `USER`       | Specifies the user that runs the application |
| `ENTRYPOINT` | Defines the main executable                  |
| `CMD`        | Provides default arguments or command        |
| `ENV`        | Sets environment variables                   |

**Remember the sequence:**

**FROM**

Select base image

**WORKDIR**

Create/set working directory

**COPY**

Copy application files

**RUN**

Install dependencies / build

**USER**

Set runtime user

**EXPOSE**

Document application port

**ENTRYPOINT / CMD**

Start application

Note: This is a learning sequence, not a mandatory order for every Dockerfile. For example, `EXPOSE` can appear before `USER`.

## **B. Kubernetes Deployment cheat sheet**

| Field        | Why do we use it?                        |
| ------------ | ---------------------------------------- |
| `apiVersion` | Specifies Kubernetes API version         |
| `kind`       | Specifies resource type                  |
| `metadata`   | Defines resource name and labels         |
| `spec`       | Defines desired configuration            |
| `replicas`   | Number of Pods                           |
| `selector`   | Identifies which Pods Deployment manages |
| `template`   | Defines the Pod configuration            |
| `containers` | Defines containers inside the Pod        |
| `image`      | Specifies container image                |
| `ports`      | Documents container ports                |

## **C. Kubernetes Service cheat sheet**

| Field        | Why do we use it?                   |
| ------------ | ----------------------------------- |
| `apiVersion` | API version                         |
| `kind`       | Service resource                    |
| `metadata`   | Service name                        |
| `spec`       | Service configuration               |
| `type`       | ClusterIP / NodePort / LoadBalancer |
| `selector`   | Identifies target Pods              |
| `ports`      | Defines service ports               |
| `targetPort` | Application container port          |

**The most important relationship to remember:**

**Deployment Pod labels**

```
labels:
  app: my-app
```

**Deployment selector**

```
matchLabels:
  app: my-app
```

**Service selector**

```
selector:
  app: my-app
```

All three must match

This relationship is more important than memorizing the entire YAML.

# **Part 2. Hands-on Dockerfile assignments**

Start with Python because it is easier to build and test. Then repeat the same concepts with Java and Maven.

## **Activity 1 – Write your first Python Dockerfile**



Beginner

&#x20;Difficulty: 2/10



**Scenario:** You have a Python application that runs on port 5000.

Create this project:

```
python-app/
├── app.py
├── requirements.txt
└── Dockerfile
```

Your `app.py`:

```
from flask import Flaskapp = Flask(__name__)@app.route("/")def home():    return "Welcome to my Docker application!"if __name__ == "__main__":    app.run(host="0.0.0.0", port=5000)
```

Your `requirements.txt`:

```
flask
```

**Your task:** Write the Dockerfile from scratch.

Requirements:

1. Use Python 3.12 slim image.
2. Set working directory to `/app`.
3. Copy requirements file first.
4. Install dependencies.
5. Copy application source code.
6. Expose port 5000.
7. Start application using Python.

**Hints (don't look at the answer immediately)**

- Which instruction selects Python image?
- Which instruction creates the working directory?
- Why should requirements be copied before application code?
- Which instruction installs Flask?
- How will you start `app.py`?

**Testing commands:**

```
docker build -t python-app:v1 .

docker images

docker run -d -p 5000:5000 \
  --name python-container python-app:v1

docker ps

curl http://localhost:5000
```

Expected output:

```
Welcome to my Docker application!
```

**Learning objective:** You should be able to write a basic Dockerfile without looking at any reference.

## **Activity 2 – Modify the Dockerfile**



Beginner

&#x20;Difficulty: 3/10



Take Activity 1 and make these changes:

1. Create a non-root user called `appuser`.
2. Run the application using `appuser`.
3. Set an environment variable `APP_ENV=production`.
4. Keep the application accessible on port 5000.
5. Rebuild and run the image.

**Your task:** Modify your existing Dockerfile without copying a reference.

Questions to answer:

- Why should we avoid running containers as root?
- What is the purpose of `ENV`?
- What is the difference between `RUN` and `CMD`?
- How can you check which user is running inside a container?

Useful commands:

```
docker exec -it python-container whoami

docker inspect python-container

docker logs python-container
```

## **Activity 3 – Write a multi-stage Python Dockerfile**



Intermediate

&#x20;Difficulty: 5/10



Now create a multi-stage Dockerfile.

Requirements:

| Stage               | Requirements                   |
| ------------------- | ------------------------------ |
| Build               | Python 3.12 slim               |
| Working directory   | `/app`                         |
| Dependencies        | Install using requirements.txt |
| Dependency location | `/install`                     |
| Runtime             | Python 3.12 slim               |
| User                | appuser                        |
| Port                | 5000                           |

Your Dockerfile must contain:

- Two `FROM` instructions.
- One named build stage.
- Dependency installation in the build stage.
- Dependency copying into the runtime stage.
- Application code copying.
- Non-root execution.

**Important question:** Why do we use two stages instead of installing everything in one image?

Expected understanding: The runtime image should contain only what is needed to execute the application, not unnecessary build tools and intermediate build files.

## **Activity 4 – Write a Java Maven multi-stage Dockerfile**



Intermediate

&#x20;Difficulty: 6/10



Now repeat the process with Java.

Project structure:

```
java-app/
├── pom.xml
├── src/
│   └── main/
│       └── java/
│           └── com/example/
│               └── Application.java
└── Dockerfile
```

Requirements:

1. Build stage must use Maven 3.9.9 with Java 17.
2. Set working directory to `/app`.
3. Copy source code.
4. Run Maven build.
5. Runtime stage must use Java 17 JRE.
6. Create non-root user `appuser`.
7. Copy the generated JAR into runtime stage.
8. Expose port 8080.
9. Start the JAR using Java.

**Your challenge:** Write the complete Dockerfile without looking at your previous example.

Remember this logic:

```
Maven image
    ↓
Copy Java source code
    ↓
Maven package
    ↓
Generate JAR
    ↓
Java JRE image
    ↓
Copy JAR
    ↓
Run Java application
```

# **Part 3. Hands-on Kubernetes Deployment assignments**

Now we will practice writing Kubernetes YAML.

Use your existing Kind cluster (`devops-cluster`) for these exercises.

First verify:

```
kind get clusters

kubectl get nodes

kubectl cluster-info
```

## **Activity 5 – Create Deployment YAML from scratch**



Beginner

&#x20;Difficulty: 3/10



**Scenario:** Your company wants to deploy an Nginx application with three replicas.

Requirements:

| Parameter      | Value       |
| -------------- | ----------- |
| API version    | apps/v1     |
| Kind           | Deployment  |
| Name           | my-app      |
| Labels         | app: my-app |
| Replicas       | 3           |
| Image          | nginx:1.23  |
| Container port | 80          |

**Your task:** Create `deployment.yaml` from a blank file.

You must remember the hierarchy:

```
apiVersion
kind
metadata
  name
  labels

spec
  replicas
  selector
    matchLabels
  template
    metadata
      labels
    spec
      containers
        name
        image
        ports
```

Don't copy this hierarchy directly into your file. Use it as a checklist and write the actual YAML yourself.

**Execute:**

```
kubectl apply -f deployment.yaml

kubectl get deployments

kubectl get pods -o wide

kubectl describe deployment my-app
```

**Practice questions:**

1. Why do we use `replicas: 3`?
2. Why do we need `selector`?
3. What is the purpose of `template`?
4. What happens if the Pod labels don't match `matchLabels`?
5. What happens if one Pod crashes?

## **Activity 6 – Create Service YAML from scratch**



Beginner

&#x20;Difficulty: 4/10



Your Nginx Deployment is already running.

Now expose the application internally using a Kubernetes Service.

Requirements:

| Parameter    | Value          |
| ------------ | -------------- |
| API version  | v1             |
| Kind         | Service        |
| Name         | my-app-service |
| Type         | ClusterIP      |
| Selector     | app: my-app    |
| Service port | 80             |
| Target port  | 80             |

**Your task:** Write `service.yaml` yourself.

Remember the hierarchy:

```
apiVersion
kind
metadata
  name

spec
  type
  selector
  ports
    port
    targetPort
```

Test:

```
kubectl apply -f service.yaml

kubectl get svc

kubectl describe svc my-app-service

kubectl get endpoints my-app-service
```

Expected result: The Service should have three Pod endpoints.

## **Activity 7 – Connect Deployment and Service**



Intermediate

&#x20;Difficulty: 6/10



Now combine your knowledge.

**Scenario:** Deploy an application with the following requirements:

- Three Nginx replicas.
- Deployment name: `production-app`.
- Pod label: `app: production`.
- Service name: `production-service`.
- Service type: NodePort.
- Service port: 80.
- Container port: 80.
- NodePort: 30080.

Your task:

1. Write Deployment YAML.
2. Write Service YAML.
3. Apply both files.
4. Verify that three Pods are running.
5. Verify that Service endpoints are available.
6. Access the application through the NodePort.

Commands:

```
kubectl apply -f deployment.yaml

kubectl apply -f service.yaml

kubectl get pods

kubectl get svc

kubectl get endpoints

kubectl describe svc production-service
```

For your Kind environment, NodePort access depends on the node port mapping and host networking configuration. Verify your mapping before testing from outside the cluster.

# **Part 4. Troubleshooting challenges**

This is where you will develop real understanding rather than just remembering syntax.

For every challenge, intentionally introduce the mistake and troubleshoot it.

| Challenge | Introduce this mistake                       | What should you discover?                   |
| --------- | -------------------------------------------- | ------------------------------------------- |
| 1         | Change `matchLabels` to `matchlabels`        | YAML/API validation error                   |
| 2         | Change Service selector to `app: wrong-app`  | No matching endpoints                       |
| 3         | Change container port to 8080 for Nginx      | Port configuration mismatch                 |
| 4         | Change image to an invalid image name        | ImagePullBackOff                            |
| 5         | Change replicas from 3 to 5                  | Kubernetes creates two additional Pods      |
| 6         | Delete one running Pod                       | Deployment creates a replacement            |
| 7         | Change Service type to NodePort              | Service gets a NodePort                     |
| 8         | Use incorrect indentation under `containers` | YAML parsing or Kubernetes validation error |

Useful troubleshooting commands:

```
kubectl get all

kubectl get pods -o wide

kubectl describe pod <pod-name>

kubectl get events --sort-by=.metadata.creationTimestamp

kubectl logs <pod-name>

kubectl describe svc my-app-service

kubectl get endpoints my-app-service

kubectl get deployment my-app -o yaml
```

# **Part 5. Your final real-world project**



Capstone project

&#x20;Difficulty: 8/10



Now combine Dockerfile, Deployment and Service into one project.

**Scenario:** Your company has a Python application. You need to containerize it and deploy it on Kubernetes.

[[Discussion on "I Ran 9 Kubernetes Labs on a Local KIND Cluster — Here Is Everything I Learned" | Hashnode](https://images.openai.com/static-rsc-4/ZqSMmnLl8nreTYChh8YBR2rwSAaUGmxqVkQaDbThuIhFwUxstoLKMuYv6mUfJ2M8jny0OnYP5Lw8cr42ZX8iDRsT-yRyE3k9DRGxWtFtjMgCtpcQZhCW1n48M526r2O2jVo4LBRYfhPZqWGim3DL8WWZb4Pt6Z9kz-P7Aynu4WM?purpose=inline)](https://images.openai.com/static-rsc-4/ZqSMmnLl8nreTYChh8YBR2rwSAaUGmxqVkQaDbThuIhFwUxstoLKMuYv6mUfJ2M8jny0OnYP5Lw8cr42ZX8iDRsT-yRyE3k9DRGxWtFtjMgCtpcQZhCW1n48M526r2O2jVo4LBRYfhPZqWGim3DL8WWZb4Pt6Z9kz-P7Aynu4WM?purpose=inline)

[[hashnode.com](https://hashnode.com/posts/i-ran-9-kubernetes-labs-on-a-local-kind-cluster-here-is-everything-i-learned/69ee64a13d6a492cdd3f33a6?utm_source=chatgpt.com)](https://hashnode.com/posts/i-ran-9-kubernetes-labs-on-a-local-kind-cluster-here-is-everything-i-learned/69ee64a13d6a492cdd3f33a6?utm_source=chatgpt.com)

Your final project structure should look like this:

```
my-devops-project/
│
├── app/
│   ├── app.py
│   └── requirements.txt
│
├── Dockerfile
│
└── kubernetes/
    ├── deployment.yaml
    └── service.yaml
```

**Project requirements**

| Component             | Requirement      |
| --------------------- | ---------------- |
| Application           | Python Flask     |
| Docker base image     | Python 3.12 slim |
| Docker image          | my-app:v1        |
| Container port        | 5000             |
| Kubernetes Deployment | my-app           |
| Replicas              | 3                |
| Kubernetes Service    | my-app-service   |
| Service type          | NodePort         |
| NodePort              | 30080            |

Your workflow:

**Write Python application**

**Write Dockerfile**

**Build Docker image**

**Run and test Docker container**

**Write Deployment YAML**

**Write Service YAML**

**Deploy to Kubernetes**

Application running successfully

Commands you should be able to execute without help:

```
# Docker
docker build -t my-app:v1 .

docker run -d -p 5000:5000 my-app:v1

docker ps

docker logs <container-id>

# Kubernetes
kubectl apply -f kubernetes/deployment.yaml

kubectl apply -f kubernetes/service.yaml

kubectl get pods

kubectl get deployments

kubectl get services

kubectl get endpoints
```

# **Part 6. Important corrections to your original files**

Before starting, understand these mistakes in your submitted YAML.

**Your Deployment had:**

```
selector:
  matchLabels:
    name: my-app
  template:
```

`template` must be a sibling of `selector` under `spec`, not inside `selector`.

Also, your selector uses `name: my-app`, but your Pod template uses `app: my-app`. They must match.

**Your Service had:**

```
selector:
  app: my-app
  ports:
```

`ports` must be a sibling of `selector`, not nested inside it.

**Correct structure to remember:**

```

apiVersion: apps/v1
kind: Deployment
metadata:
  name: my-app
spec:
  replicas: 3
  selector:
    matchLabels:
      app: my-app
  template:
    metadata:
      labels:
        app: my-app
    spec:
      containers:
        - name: my-app
          image: nginx:1.23
          ports:
            - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: my-app-service
spec:
  type: ClusterIP
  selector:
    app: my-app
  ports:
    - port: 80
      targetPort: 80

```

One more important point about your Dockerfiles:

- Your Java multi-stage Dockerfile is structurally correct.
- Your Python multi-stage Dockerfile should copy the application from the build stage using `COPY --from=build --chown=appuser /app /app` if you intend to copy the already-staged application files. This also makes the stage dependency explicit.
- `EXPOSE` does not publish a port by itself. Docker `-p` or a Kubernetes Service provides access.

# **Part 7. Your daily practice routine**

I recommend spending 45 minutes daily.

| Time       | Activity                          |
| ---------- | --------------------------------- |
| 10 minutes | Write Dockerfile from memory      |
| 10 minutes | Write Deployment YAML from memory |
| 10 minutes | Write Service YAML from memory    |
| 10 minutes | Deploy and troubleshoot           |
| 5 minutes  | Explain why each line is required |

Use this rule:

**Day 1:** Learn with reference.

**Day 2:** Write without reference.

**Day 3:** Write without reference and introduce mistakes.

**Day 4:** Explain each line verbally as if you are in an interview.

**Day 5:** Complete the same exercise with a different application and different ports.

# **Let's start your first practical test**

I want you to write the files yourself rather than simply read my answers.

## **Assignment 1 – Write a Dockerfile**

Beginner level

**Choose your challenge**

Python application Dockerfile

Java Maven multi-stage Dockerfile

Kubernetes Deployment YAML

Kubernetes Service YAML

**Requirements:**

- Base image: Python 3.12 slim
- Working directory: `/app`
- Copy requirements.txt
- Install dependencies
- Copy application code
- Expose port 5000
- Start `app.py`

**Write your complete file here:**

Submit my assignment for review

I'll review your file like a technical interviewer: syntax, indentation, logic, missing fields, and why each line is required.

**My goal is that after completing these activities, you should be able to write Dockerfiles, Deployment YAML and Service YAML from a blank page without memorizing or copying examples.**