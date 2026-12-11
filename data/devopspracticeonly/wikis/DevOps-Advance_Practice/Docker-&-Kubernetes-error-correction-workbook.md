Absolutely. Error correction exercises are one of the best ways to improve your Docker and Kubernetes troubleshooting skills.

I'll give you **20 debugging problems** containing intentionally incorrect Dockerfiles, Deployment YAMLs, Service YAMLs, and combined configurations.

Your task is to:

1. Identify all mistakes.
2. Correct the files.
3. Explain why each mistake causes a problem.
4. Write the corrected configuration.

**I am providing problems only, not solutions.**

# **Docker & Kubernetes error correction workbook**

## **Level 1 – Dockerfile error correction**

### **Problem 1: Incorrect Dockerfile instructions**

Easy

**Scenario:** Your Python application is failing during Docker build.

Find and correct all mistakes.

```

FROM python:3.12-slim

WORKDIR app

COPY requirements.txt

RUN pip install requirements.txt

COPY app.py /app

EXPOSE 5000

CMD ["app.py"]

```

Requirements:

- Application directory: `/app`
- Install Flask using requirements.txt
- Application file: `app.py`
- Port: 5000
- Start the Python application.

### **Problem 2: Incorrect non-root user configuration**

Easy

**Scenario:** Your Docker container fails to start after introducing a non-root user.

Find all mistakes.

```

FROM python:3.12-slim

WORKDIR /app

COPY . .

USER appuser

RUN useradd -r appuser

EXPOSE 5000

CMD ["python", "app.py"]

```

Requirements:

- Create a non-root user.
- Ensure application files are accessible.
- Run the application using that user.

### **Problem 3: Incorrect ENTRYPOINT and CMD**

Easy

**Scenario:** Your Python container starts but fails to execute the application.

```

FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

EXPOSE 5000

ENTRYPOINT ["app.py"]

CMD ["python"]

```

Requirements:

- Start the application using Python.
- Understand the difference between ENTRYPOINT and CMD.
- Make the container execute `python app.py`.

### **Problem 4: Incorrect Java Dockerfile**

Medium

**Scenario:** Your Java application fails during Docker image creation.

```

FROM maven:3.9.9-eclipse-temurin-17

WORKDIR app

COPY . .

RUN mvn clean package

FROM eclipse-temurin:17-jre

WORKDIR /app

COPY /app/target/*.jar app.jar

EXPOSE 8080

CMD ["java", "app.jar"]

```

Requirements:

- Use a multi-stage build.
- Copy the JAR from the correct build stage.
- Start the JAR correctly.
- Use port 8080.

### **Problem 5: Incorrect Docker image optimization**

Medium

**Scenario:** Your production Docker image is unnecessarily large.

Find the design problems.

```

FROM maven:3.9.9-eclipse-temurin-17

WORKDIR /app

COPY . .

RUN mvn clean package

EXPOSE 8080

CMD ["java", "-jar", "target/app.jar"]

```

Requirements:

- Separate build and runtime stages.
- Use a JRE runtime image.
- Copy only the required JAR.
- Run as a non-root user.

## **Level 2 – Multi-stage Dockerfile debugging**

### **Problem 6: Incorrect dependency copying**

Medium

**Scenario:** Your Python image builds successfully, but the application cannot find Flask at runtime.

```

FROM python:3.12-slim AS build

WORKDIR /app

COPY requirements.txt .

RUN pip install --prefix=/install -r requirements.txt

FROM python:3.12-slim

WORKDIR /app

COPY --from=build /install /app

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]

```

Requirements:

- Correct the dependency installation location.
- Correct the dependency copying destination.
- Ensure Python can import installed packages.

### **Problem 7: Incorrect ownership**

Medium

**Scenario:** Your container runs with a non-root user, but the application cannot access its files.

```

FROM python:3.12-slim

WORKDIR /app

RUN useradd -r appuser

COPY . .

USER appuser

EXPOSE 5000

CMD ["python", "app.py"]

```

Requirements:

- Correct file ownership.
- Run as appuser.
- Ensure the application can read its source files and write to any required directories.

### **Problem 8: Incorrect Maven build stage**

Hard

**Scenario:** Your Docker build fails because Maven cannot find the project configuration.

```

FROM maven:3.9.9-eclipse-temurin-17 AS build

WORKDIR /app

COPY src/ .

RUN mvn clean package

FROM eclipse-temurin:17-jre

WORKDIR /app

COPY --from=build /app/target/*.jar app.jar

EXPOSE 8080

ENTRYPOINT ["java", "-jar"]

CMD ["app.jar"]

```

Requirements:

- Identify missing project files.
- Correct the build context copying.
- Ensure Maven can locate `pom.xml`.
- Preserve the multi-stage structure.

# **Level 3 – Kubernetes Deployment error correction**

### **Problem 9: Incorrect API version and field names**

Easy

**Scenario:** Kubernetes rejects your Deployment configuration.

```

apiVersion: v1
kind: Deployment

metadata:
  name: my-app

spec:
  replicas: 3

  selector:
    matchlabels:
      app: my-app

  template:
    metadata:
      labels:
        app: my-app

    spec:
      Container:
        - name: my-app
          image: nginx:1.23
          ports:
            - ContainerPort: 80

```

Requirements:

- Correct API version.
- Correct field capitalization.
- Correct container declaration.
- Correct port declaration.

### **Problem 10: Deployment selector mismatch**

Easy

**Scenario:** Kubernetes rejects the Deployment.

```

apiVersion: apps/v1
kind: Deployment

metadata:
  name: payment-app

spec:
  replicas: 3

  selector:
    matchLabels:
      app: payment

  template:
    metadata:
      labels:
        app: orders

    spec:
      containers:
        - name: payment
          image: nginx:1.23
          ports:
            - containerPort: 80

```

Requirements:

- Identify the selector mismatch.
- Correct the Pod template labels.
- Ensure Deployment validation succeeds.

### **Problem 11: Incorrect YAML hierarchy**

Medium

**Scenario:** Your Deployment YAML has incorrect indentation.

```

apiVersion: apps/v1
kind: Deployment

metadata:
  name: web-app

spec:
  replicas: 2

  selector:
    matchLabels:
      app: web-app

    template:
      metadata:
        labels:
          app: web-app

      spec:
        containers:
          - name: web-app
            image: nginx:1.23
            ports:
              - containerPort: 80

```

Requirements:

- Identify the incorrectly nested field.
- Correct the hierarchy.
- Ensure the Deployment creates two Pods.

### **Problem 12: Incorrect resource configuration**

Medium

**Scenario:** Your Pod cannot be created because of an invalid resource configuration.

```

apiVersion: apps/v1
kind: Deployment
metadata:
  name: resource-app

spec:
  replicas: 2
  selector:
    matchLabels:
      app: resource-app

  template:
    metadata:
      labels:
        app: resource-app

    spec:
      containers:
        - name: resource-app
          image: nginx:1.23
          ports:
            - containerPort: 80

          resources:
            request:
              cpu: 100m
              memory: 128Mi

            limit:
              cpu: 500m
              memory: 256Mi

```

Requirements:

- Identify incorrect resource field names.
- Correct requests and limits.
- Maintain the requested CPU and memory values.

# **Level 4 – Kubernetes Service error correction**

### **Problem 13: Incorrect Service configuration**

Easy

**Scenario:** Kubernetes rejects your Service YAML.

```

apiVersion: v1
kind: Service

metadata:
  name: my-app-service

spec:
  type: Cluster

  Selector:
    app: my-app

  Ports:
    - port: 80
      targetPort: 80

```

Requirements:

- Correct Service type.
- Correct field names.
- Correct YAML indentation.

### **Problem 14: Service selector mismatch**

Easy

**Scenario:** Your Service is created, but it has no endpoints.

Deployment Pod labels:

```
labels:
  app: frontend
```

Service:

```

apiVersion: v1
kind: Service

metadata:
  name: frontend-service

spec:
  type: ClusterIP

  selector:
    app: backend

  ports:
    - port: 80
      targetPort: 80

```

Requirements:

- Identify why endpoints are empty.
- Correct the Service selector.
- Explain the relationship between Pod labels and Service selectors.

### **Problem 15: Incorrect NodePort configuration**

Medium

**Scenario:** You want to expose Nginx using NodePort, but the Service configuration is incorrect.

```

apiVersion: v1
kind: Service

metadata:
  name: nginx-service

spec:
  type: NodePort

  selector:
    app: nginx

  ports:
    - port: 8080
      targetPort: 80
      nodePort: 28000

```

Requirements:

- Use NodePort 30080.
- Use Service port 80.
- Keep targetPort 80.
- Verify the valid NodePort range.

# **Level 5 – Real-world Docker + Kubernetes debugging**

### **Problem 16: Application not accessible**

Hard

**Scenario:** Your Python Flask application is running inside Kubernetes, but you cannot access it through the Service.

Dockerfile:

```
FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

EXPOSE 5000

CMD ["python", "app.py"]
```

Deployment:

```

apiVersion: apps/v1
kind: Deployment
metadata:
  name: flask-app
spec:
  replicas: 3
  selector:
    matchLabels:
      app: flask
  template:
    metadata:
      labels:
        app: flask
    spec:
      containers:
        - name: flask
          image: flask-app:v1
          ports:
            - containerPort: 8080

```

Service:

```

apiVersion: v1
kind: Service
metadata:
  name: flask-service
spec:
  type: ClusterIP
  selector:
    app: flask
  ports:
    - port: 80
      targetPort: 8080

```

Requirements:

- Identify all port-related problems.
- Check whether Flask listens on the correct interface.
- Correct Deployment and Service configurations.
- Verify connectivity.

### **Problem 17: ImagePullBackOff**

Hard

**Scenario:** Your Deployment is showing `ImagePullBackOff`.

Deployment:

```
containers:
  - name: my-app
    image: my-app:v1
```

Your environment:

- Docker image exists on your local machine.
- Kubernetes cluster is created using Kind.
- Image is not available in the Kind node.

Requirements:

1. Identify why Kubernetes cannot find the image.
2. Determine how to make the image available to Kind.
3. Correct the image configuration if required.
4. Verify that Pods start successfully.

### **Problem 18: CrashLoopBackOff**

Hard

**Scenario:** Your Python application enters CrashLoopBackOff.

Dockerfile:

```
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

EXPOSE 5000

CMD ["python", "application.py"]
```

Actual project structure:

```
python-app/
├── app.py
├── requirements.txt
└── Dockerfile
```

Requirements:

1. Identify the incorrect application startup configuration.
2. Correct the Dockerfile.
3. Rebuild the image.
4. Verify container logs.
5. Confirm the Pod becomes Running.

### **Problem 19: Deployment update not working**

Hard

**Scenario:** You updated the Deployment image, but Kubernetes continues running the old version.

Original:

```
image: nginx:1.23
```

Updated:

```
image: nginx:latest
```

Requirements:

1. Identify possible reasons why the update is not reflected.
2. Verify the Deployment image.
3. Check rollout status.
4. Check whether new Pods were created.
5. Verify the running image.

### **Problem 20: Complete production deployment debugging**

Expert

**Scenario:** You deployed a Java application on Kubernetes. The Deployment and Service are created, but the application is not accessible.

Dockerfile:

```

FROM maven:3.9.9-eclipse-temurin-17 AS build

WORKDIR /app

COPY . .

RUN mvn clean package -DskipTests

FROM eclipse-temurin:17-jre

WORKDIR /app

RUN useradd -r appuser

COPY --from=build /app/target/*.jar app.jar

USER appuser

EXPOSE 8080

CMD ["java", "app.jar"]

```

Deployment:

```

apiVersion: apps/v1
kind: Deployment
metadata:
  name: java-app

spec:
  replicas: 3

  selector:
    matchLabels:
      app: java

  template:
    metadata:
      labels:
        app: backend

    spec:
      containers:
        - name: java-app
          image: java-app:v1
          ports:
            - containerPort: 8080

```

Service:

```

apiVersion: v1
kind: Service

metadata:
  name: java-service

spec:
  type: ClusterIP

  selector:
    app: backend

  ports:
    - port: 8080
      targetPort: 80

```

**Your debugging requirements:**

- Identify Dockerfile startup problems.
- Check JAR execution.
- Verify Deployment selectors.
- Verify Pod labels.
- Check Service selectors.
- Check Service targetPort.
- Verify application listening port.
- Determine why the application cannot be accessed.
- Correct all three files.

# **Your error correction scorecard**

## **Debugging progress**

**Completed problems**

# **0/20**

Problem 1: Dockerfile instructions

Problem 2: Non-root user order

Problem 3: ENTRYPOINT and CMD

Problem 4: Java Dockerfile

Problem 5: Docker image optimization

Problem 6: Python dependency copying

Problem 7: File ownership

Problem 8: Maven build context

Problem 9: Deployment API and capitalization

Problem 10: Deployment selector mismatch

Problem 11: Deployment indentation

Problem 12: Resource requests and limits

Problem 13: Service fields

Problem 14: Service selector

Problem 15: NodePort

Problem 16: Application port connectivity

Problem 17: Kind image availability

Problem 18: CrashLoopBackOff

Problem 19: Deployment rollout

Problem 20: Complete Java deployment

## **How I want you to practice**

For every problem, submit your answer in this format:

```
Problem Number: 1

1. Mistakes identified:
2. Corrected Dockerfile/YAML:
3. Why were these mistakes happening?
4. How will I verify the fix?
```

**Start with Problems 1–5.** Don't attempt all 20 at once.

I'll review your corrections as if you're troubleshooting a real production issue in a DevOps interview.