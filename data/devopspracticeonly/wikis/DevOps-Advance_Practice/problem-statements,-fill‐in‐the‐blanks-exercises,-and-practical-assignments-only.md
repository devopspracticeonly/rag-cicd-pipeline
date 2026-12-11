<html>
<body>
<!--StartFragment--><div><div></div><div><div><p><span>Understood. You want </span><span><span><strong>problem statements, fill-in-the-blanks exercises, and practical assignments only</strong></span></span><span> — without solutions or completed YAML files.</span></p><p><span>I'll structure these like a DevOps practical workbook. You complete the missing lines, and then I can evaluate your answers.</span></p><h1><span><strong>Docker &amp; Kubernetes hands-on workbook</strong></span></h1><div><p><span><span><strong>Your practice syllabus</strong></span></span></p><div><p><span>Total exercises</span></p><p><span><span><strong>20</strong></span></span></p></div><div><p><span>Difficulty</span></p><p><span><span><strong>Beginner → Advanced</strong></span></span></p></div><div><p><span>Topics</span></p><p><span><span><strong>Docker, Python, Java, Kubernetes</strong></span></span></p></div><div><p><span>Solutions</span></p><p><span><span><strong>Not provided</strong></span></span></p></div></div><h2><span><strong>Level 1 – Dockerfile fill in the blanks</strong></span></h2><h3><span><strong>Exercise 1: Basic Python Dockerfile</strong></span></h3><div>Easy</div><p><span><span><strong>Problem:</strong></span></span><span> You have a Python Flask application. Create a Dockerfile using Python 3.12 slim.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>Working directory </span><code><span>/app</span></code></p></div></div></li><li><div><div><p><span>Copy requirements.txt</span></p></div></div></li><li><div><div><p><span>Install dependencies</span></p></div></div></li><li><div><div><p><span>Copy application code</span></p></div></div></li><li><div><div><p><span>Expose port 5000</span></p></div></div></li><li><div><div><p><span>Execute app.py</span></p></div></div></li></ul><p><span>Complete the blanks:</span></p><div><pre dir="ltr"><code>
# Select Python 3.12 slim base image
_____ python:3.12-slim

# Set working directory
_____ /app

# Copy requirements file
_____ requirements.txt .

# Install dependencies
_____ pip install --no-cache-dir -r requirements.txt

# Copy application code
_____ . .

# Expose application port
_____ 5000

# Start application
_____ ["python", "app.py"]
</code></pre></div><h3><span><strong>Exercise 2: Dockerfile with non-root user</strong></span></h3><div>Easy</div><p><span><span><strong>Problem:</strong></span></span><span> Modify your Python Dockerfile to run the application using a non-root user.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>Base image: Python 3.12 slim</span></p></div></div></li><li><div><div><p><span>Working directory: </span><code><span>/app</span></code></p></div></div></li><li><div><div><p><span>Create user </span><code><span>appuser</span></code></p></div></div></li><li><div><div><p><span>Copy application files</span></p></div></div></li><li><div><div><p><span>Change execution user</span></p></div></div></li><li><div><div><p><span>Expose port 5000</span></p></div></div></li></ul><div><pre dir="ltr"><code>
FROM python:3.12-slim

_____ /app

# Create non-root user
_____ useradd -r appuser

COPY . .

# Switch to non-root user
_____ appuser

_____ 5000

_____ ["python", "app.py"]
</code></pre></div><h3><span><strong>Exercise 3: Dockerfile environment variables</strong></span></h3><div>Medium</div><p><span><span><strong>Problem:</strong></span></span><span> Your application requires environment variables.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>Base image: Python 3.12 slim</span></p></div></div></li><li><div><div><p><span>Working directory: </span><code><span>/app</span></code></p></div></div></li><li><div><div><p><span>Environment variable </span><code><span>APP_ENV=production</span></code></p></div></div></li><li><div><div><p><span>Environment variable </span><code><span>PORT=5000</span></code></p></div></div></li><li><div><div><p><span>Expose port 5000</span></p></div></div></li><li><div><div><p><span>Start app.py</span></p></div></div></li></ul><div><pre dir="ltr"><code>
FROM python:3.12-slim

WORKDIR /app

# Define application environment
_____ APP_ENV=production

# Define application port
_____ PORT=5000

COPY . .

RUN pip install -r requirements.txt

_____ 5000

_____ ["python", "app.py"]
</code></pre></div><h3><span><strong>Exercise 4: Java Maven Dockerfile</strong></span></h3><div>Medium</div><p><span><span><strong>Problem:</strong></span></span><span> Build a Java application using Maven and Java 17.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>Maven 3.9.9</span></p></div></div></li><li><div><div><p><span>Eclipse Temurin Java 17</span></p></div></div></li><li><div><div><p><span>Working directory </span><code><span>/app</span></code></p></div></div></li><li><div><div><p><span>Copy source code</span></p></div></div></li><li><div><div><p><span>Run Maven package</span></p></div></div></li><li><div><div><p><span>Expose port 8080</span></p></div></div></li><li><div><div><p><span>Execute generated JAR</span></p></div></div></li></ul><div><pre dir="ltr"><code>
# Build stage
_____ maven:3.9.9-eclipse-temurin-17 AS build

_____ /app

_____ . .

# Build Java application
_____ mvn clean package -DskipTests

# Runtime stage
_____ eclipse-temurin:17-jre

WORKDIR /app

# Copy generated JAR
_____ --from=build /app/target/*.jar app.jar

_____ 8080

_____ ["java", "-jar", "app.jar"]
</code></pre></div><h2><span><strong>Level 2 – Multi-stage Dockerfile exercises</strong></span></h2><h3><span><strong>Exercise 5: Python multi-stage Dockerfile</strong></span></h3><div>Medium</div><p><span><span><strong>Problem:</strong></span></span><span> Create a multi-stage Python Dockerfile.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>Stage 1: Python 3.12 slim, named </span><code><span>build</span></code></p></div></div></li><li><div><div><p><span>Stage 2: Python 3.12 slim</span></p></div></div></li><li><div><div><p><span>Install requirements into </span><code><span>/install</span></code></p></div></div></li><li><div><div><p><span>Copy dependencies into runtime image</span></p></div></div></li><li><div><div><p><span>Create </span><code><span>appuser</span></code></p></div></div></li><li><div><div><p><span>Copy application files</span></p></div></div></li><li><div><div><p><span>Run application as </span><code><span>appuser</span></code></p></div></div></li><li><div><div><p><span>Expose port 5000</span></p></div></div></li></ul><div><pre dir="ltr"><code>
# Stage 1
FROM python:3.12-slim AS _____

WORKDIR _____

COPY _____ .

RUN pip install --no-cache-dir --prefix=_____ -r _____

# Stage 2
FROM python:3.12-slim

WORKDIR /app

RUN useradd -r _____

# Copy installed dependencies
COPY --from=_____ _____ _____

# Copy application code
COPY --chown=_____ _____ _____

USER _____

EXPOSE _____

ENTRYPOINT _____

CMD _____
</code></pre></div><h3><span><strong>Exercise 6: Java multi-stage Dockerfile</strong></span></h3><div>Medium</div><p><span><span><strong>Problem:</strong></span></span><span> Create a production-ready Java Dockerfile.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>Build image: Maven 3.9.9 + Java 17</span></p></div></div></li><li><div><div><p><span>Runtime image: Java 17 JRE</span></p></div></div></li><li><div><div><p><span>Named build stage</span></p></div></div></li><li><div><div><p><span>Create non-root user</span></p></div></div></li><li><div><div><p><span>Copy JAR with ownership</span></p></div></div></li><li><div><div><p><span>Use ENTRYPOINT and CMD separately</span></p></div></div></li><li><div><div><p><span>Expose port 8080</span></p></div></div></li></ul><div><pre dir="ltr"><code>
FROM _____ AS build

WORKDIR _____

COPY _____ .

RUN mvn _____

FROM _____

WORKDIR /app

RUN useradd -r _____

COPY --from=_____ --chown=_____ _____ _____

USER _____

EXPOSE _____

ENTRYPOINT _____

CMD _____
</code></pre></div><div></div><h1><span><strong>Level 3 – Kubernetes Deployment YAML</strong></span></h1><h3><span><strong>Exercise 7: Basic Deployment</strong></span></h3><div>Easy</div><p><span><span><strong>Problem:</strong></span></span><span> Deploy an Nginx application with three replicas.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>API version: apps/v1</span></p></div></div></li><li><div><div><p><span>Kind: Deployment</span></p></div></div></li><li><div><div><p><span>Name: my-app</span></p></div></div></li><li><div><div><p><span>Label: app: my-app</span></p></div></div></li><li><div><div><p><span>Replicas: 3</span></p></div></div></li><li><div><div><p><span>Image: nginx:1.23</span></p></div></div></li><li><div><div><p><span>Container port: 80</span></p></div></div></li></ul><div><pre dir="ltr"><code>
apiVersion: _____
kind: _____

metadata:
  name: _____
  labels:
    app: _____

spec:
  replicas: _____

  selector:
    _____:
      app: _____

  template:
    metadata:
      labels:
        app: _____

    spec:
      _____:
        - name: _____
          image: _____
          ports:
            - _____: _____
</code></pre></div><h3><span><strong>Exercise 8: Deployment with matching labels</strong></span></h3><div>Medium</div><p><span><span><strong>Problem:</strong></span></span><span> Deploy an application named </span><code><span>payment-app</span></code><span>.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>Three replicas</span></p></div></div></li><li><div><div><p><span>Deployment selector: </span><code><span>app: payment</span></code></p></div></div></li><li><div><div><p><span>Pod template label: </span><code><span>app: payment</span></code></p></div></div></li><li><div><div><p><span>Container name: payment-container</span></p></div></div></li><li><div><div><p><span>Image: nginx:1.23</span></p></div></div></li><li><div><div><p><span>Container port: 8080</span></p></div></div></li></ul><p><span>Fill in the missing fields.</span></p><div><pre dir="ltr"><code>
apiVersion: apps/v1
kind: Deployment

metadata:
  name: payment-app

spec:
  replicas: _____

  selector:
    matchLabels:
      app: _____

  template:
    metadata:
      labels:
        app: _____

    spec:
      containers:
        - name: _____
          image: _____
          ports:
            - containerPort: _____
</code></pre></div><h3><span><strong>Exercise 9: Deployment with resource limits</strong></span></h3><div>Medium</div><p><span><span><strong>Problem:</strong></span></span><span> Deploy a web application with CPU and memory requests and limits.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>Two replicas</span></p></div></div></li><li><div><div><p><span>Image: nginx:1.23</span></p></div></div></li><li><div><div><p><span>Container port: 80</span></p></div></div></li><li><div><div><p><span>CPU request: 100m</span></p></div></div></li><li><div><div><p><span>CPU limit: 500m</span></p></div></div></li><li><div><div><p><span>Memory request: 128Mi</span></p></div></div></li><li><div><div><p><span>Memory limit: 256Mi</span></p></div></div></li></ul><div><pre dir="ltr"><code>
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

          resources:
            requests:
              cpu: _____
              memory: _____
            limits:
              cpu: _____
              memory: _____
</code></pre></div><h3><span><strong>Exercise 10: Deployment with environment variables</strong></span></h3><div>Medium</div><p><span><span><strong>Problem:</strong></span></span><span> Deploy a Python application with environment variables.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>Image: python-app:v1</span></p></div></div></li><li><div><div><p><span>Two replicas</span></p></div></div></li><li><div><div><p><span>Container port: 5000</span></p></div></div></li><li><div><div><p><code><span>APP_ENV=production</span></code></p></div></div></li><li><div><div><p><code><span>PORT=5000</span></code></p></div></div></li></ul><div><pre dir="ltr"><code>
apiVersion: apps/v1
kind: Deployment
metadata:
  name: python-app

spec:
  replicas: _____
  selector:
    matchLabels:
      app: python-app

  template:
    metadata:
      labels:
        app: python-app

    spec:
      containers:
        - name: python-app
          image: _____
          ports:
            - containerPort: _____

          env:
            - name: _____
              value: _____
            - name: _____
              value: _____
</code></pre></div><div></div><h1><span><strong>Level 4 – Kubernetes Service YAML</strong></span></h1><h3><span><strong>Exercise 11: ClusterIP Service</strong></span></h3><div>Easy</div><p><span><span><strong>Problem:</strong></span></span><span> Expose your Nginx Deployment internally.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>Service name: my-app-service</span></p></div></div></li><li><div><div><p><span>Type: ClusterIP</span></p></div></div></li><li><div><div><p><span>Selector: app: my-app</span></p></div></div></li><li><div><div><p><span>Port: 80</span></p></div></div></li><li><div><div><p><span>TargetPort: 80</span></p></div></div></li></ul><div><pre dir="ltr"><code>
apiVersion: _____
kind: _____

metadata:
  name: _____

spec:
  type: _____

  selector:
    app: _____

  ports:
    - port: _____
      targetPort: _____
      protocol: _____
</code></pre></div><h3><span><strong>Exercise 12: NodePort Service</strong></span></h3><div>Medium</div><p><span><span><strong>Problem:</strong></span></span><span> Expose your application using NodePort.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>Service name: web-service</span></p></div></div></li><li><div><div><p><span>Type: NodePort</span></p></div></div></li><li><div><div><p><span>Selector: app: web</span></p></div></div></li><li><div><div><p><span>Service port: 80</span></p></div></div></li><li><div><div><p><span>TargetPort: 8080</span></p></div></div></li><li><div><div><p><span>NodePort: 30080</span></p></div></div></li></ul><div><pre dir="ltr"><code>
apiVersion: v1
kind: Service

metadata:
  name: _____

spec:
  type: _____

  selector:
    app: _____

  ports:
    - port: _____
      targetPort: _____
      nodePort: _____
</code></pre></div><h3><span><strong>Exercise 13: LoadBalancer Service</strong></span></h3><div>Medium</div><p><span><span><strong>Problem:</strong></span></span><span> Expose an application through an external cloud load balancer.</span></p><p><span>Requirements:</span></p><ul><li><div><div><p><span>Service name: frontend-service</span></p></div></div></li><li><div><div><p><span>Type: LoadBalancer</span></p></div></div></li><li><div><div><p><span>Selector: app: frontend</span></p></div></div></li><li><div><div><p><span>Port: 80</span></p></div></div></li><li><div><div><p><span>TargetPort: 8080</span></p></div></div></li></ul><p><span>Write the complete Service YAML from scratch.</span></p><div></div><h1><span><strong>Level 5 – Combined YAML exercises</strong></span></h1><h3><span><strong>Exercise 14: Deployment + Service</strong></span></h3><div>Medium</div><p><span><span><strong>Problem:</strong></span></span><span> Deploy a frontend application.</span></p><p><span>Requirements:</span></p><div><div>
Configuration | Value
-- | --
Deployment | frontend
Replicas | 3
Image | nginx:1.23
Pod label | app: frontend
Container port | 80
Service | frontend-service
Service type | ClusterIP
Service port | 80
Target port | 80

</div></div><p><span>Your task:</span></p><ul><li><div><div><p><span>Write the entire Deployment YAML.</span></p></div></div></li><li><div><div><p><span>Add the Service YAML in the same file.</span></p></div></div></li><li><div><div><p><span>Use YAML document separator.</span></p></div></div></li><li><div><div><p><span>Ensure all selectors match.</span></p></div></div></li></ul><h3><span><strong>Exercise 15: Python application complete deployment</strong></span></h3><div>Advanced</div><p><span><span><strong>Problem:</strong></span></span><span> Your company wants to deploy a Python Flask application.</span></p><p><span>Requirements:</span></p><ol><li><div><div><p><span>Write a multi-stage Dockerfile.</span></p></div></div></li><li><div><div><p><span>Create a non-root user.</span></p></div></div></li><li><div><div><p><span>Expose port 5000.</span></p></div></div></li><li><div><div><p><span>Build image </span><code><span>python-app:v1</span></code><span>.</span></p></div></div></li><li><div><div><p><span>Write Kubernetes Deployment YAML.</span></p></div></div></li><li><div><div><p><span>Run three replicas.</span></p></div></div></li><li><div><div><p><span>Write ClusterIP Service YAML.</span></p></div></div></li><li><div><div><p><span>Expose Service port 80.</span></p></div></div></li><li><div><div><p><span>Target container port 5000.</span></p></div></div></li></ol><p><span>Your task is to write all three files without reference.</span></p><h3><span><strong>Exercise 16: Java application complete deployment</strong></span></h3><div>Advanced</div><p><span><span><strong>Problem:</strong></span></span><span> Deploy a Java Maven application using Docker and Kubernetes.</span></p><p><span>Requirements:</span></p><ol><li><div><div><p><span>Maven 3.9.9 with Java 17 build stage.</span></p></div></div></li><li><div><div><p><span>Java 17 JRE runtime stage.</span></p></div></div></li><li><div><div><p><span>Non-root user.</span></p></div></div></li><li><div><div><p><span>Generated JAR copied into runtime image.</span></p></div></div></li><li><div><div><p><span>Application port 8080.</span></p></div></div></li><li><div><div><p><span>Kubernetes Deployment with three replicas.</span></p></div></div></li><li><div><div><p><span>Kubernetes Service with ClusterIP.</span></p></div></div></li><li><div><div><p><span>Service port 80 and targetPort 8080.</span></p></div></div></li></ol><div></div><h1><span><strong>Level 6 – Troubleshooting and logic exercises</strong></span></h1><p><span>For these, identify the mistake and write the corrected missing line. Do not simply execute the files.</span></p><h3><span><strong>Exercise 17: Deployment selector mismatch</strong></span></h3><div>Advanced</div><p><span><span><strong>Problem:</strong></span></span><span> Deployment is not accepted by Kubernetes.</span></p><div><pre dir="ltr"><code>spec:
  selector:
    matchLabels:
      app: payment

  template:
    metadata:
      labels:
        app: orders</code></pre></div><p><span>Questions:</span></p><ol><li><div><div><p><span>What is the issue?</span></p></div></div></li><li><div><div><p><span>Which field must be changed?</span></p></div></div></li><li><div><div><p><span>Why does Kubernetes require this relationship?</span></p></div></div></li></ol><h3><span><strong>Exercise 18: Service has no endpoints</strong></span></h3><div>Advanced</div><p><span><span><strong>Problem:</strong></span></span><span> Your Pods are running, but Service endpoints are empty.</span></p><p><span>Deployment:</span></p><div><pre dir="ltr"><code>template:
  metadata:
    labels:
      app: frontend</code></pre></div><p><span>Service:</span></p><div><pre dir="ltr"><code>spec:
  selector:
    app: backend</code></pre></div><p><span>Questions:</span></p><ol><li><div><div><p><span>Why are there no endpoints?</span></p></div></div></li><li><div><div><p><span>Which field should be changed?</span></p></div></div></li><li><div><div><p><span>Which command would you use to verify the fix?</span></p></div></div></li></ol><h3><span><strong>Exercise 19: Container port mismatch</strong></span></h3><div>Advanced</div><p><span><span><strong>Problem:</strong></span></span><span> Your Python application listens on port 5000.</span></p><p><span>Deployment:</span></p><div><pre dir="ltr"><code>ports:
  - containerPort: 8080</code></pre></div><p><span>Service:</span></p><div><pre dir="ltr"><code>ports:
  - port: 80
    targetPort: 8080</code></pre></div><p><span>Questions:</span></p><ol><li><div><div><p><span>What is incorrect?</span></p></div></div></li><li><div><div><p><span>Which field should be changed?</span></p></div></div></li><li><div><div><p><span>What is the difference between </span><code><span>port</span></code><span>, </span><code><span>targetPort</span></code><span> and </span><code><span>containerPort</span></code><span>?</span></p></div></div></li></ol><h3><span><strong>Exercise 20: Docker multi-stage build failure</strong></span></h3><div>Advanced</div><p><span><span><strong>Problem:</strong></span></span><span> Your Dockerfile has two stages.</span></p><div><pre dir="ltr"><code>FROM python:3.12-slim AS build

WORKDIR /app

COPY . .

RUN pip install --prefix=/install -r requirements.txt

FROM python:3.12-slim

WORKDIR /app

COPY --from=build /install /usr/local

USER appuser

CMD ["python", "app.py"]</code></pre></div><p><span>Questions:</span></p><ol><li><div><div><p><span>What happens if </span><code><span>appuser</span></code><span> was never created?</span></p></div></div></li><li><div><div><p><span>Why is the application file not explicitly copied into the runtime stage?</span></p></div></div></li><li><div><div><p><span>What additional instruction is required?</span></p></div></div></li><li><div><div><p><span>How would you ensure the copied files have correct ownership?</span></p></div></div></li></ol><div></div><h1><span><strong>Your progress tracker</strong></span></h1><div><div><p><span><span><strong>Your practical progress</strong></span></span></p><h1><span><strong>0</strong></span><span><strong>/20</strong></span></h1></div><div><div></div></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 1: Basic Python Dockerfile</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 2: Non-root Dockerfile</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 3: Environment variables</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 4: Java Dockerfile</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 5: Python multi-stage</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 6: Java multi-stage</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 7: Basic Deployment</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 8: Matching labels</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 9: Resource limits</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 10: Environment variables in Deployment</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 11: ClusterIP Service</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 12: NodePort Service</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 13: LoadBalancer Service</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 14: Combined Deployment and Service</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 15: Python complete deployment</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 16: Java complete deployment</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 17: Selector mismatch</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 18: Service endpoint troubleshooting</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 19: Port mismatch</span></span></label></div><div><input type="checkbox" disabled=""><label><span><span>Exercise 20: Multi-stage build troubleshooting</span></span></label></div>Reset progress</div><p><span><span><strong>How we'll work:</strong></span></span><span> Start with Exercise 1. Submit your filled Dockerfile. I'll check it, identify only your mistakes, and give you the next problem. I'll avoid showing the complete solution unless you explicitly request it.</span></p></div></div></div><div></div><!--EndFragment-->
</body>
</html>