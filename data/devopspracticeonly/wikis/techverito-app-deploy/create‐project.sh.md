
#!/bin/bash

ROOT="techverito-app-deploy"

# Create directories
FOLDERS=(
  "application/backend"
  "application/frontend/src"
  "application/frontend/public"

  "terraform/modules/vpc"
  "terraform/modules/eks"
  "terraform/modules/ecr"
  "terraform/modules/rds"
  "terraform/modules/iam"
  "terraform/modules/security-groups"
  "terraform/modules/jenkins"

  "terraform/environments/dev"
  "terraform/environments/test"
  "terraform/environments/prod"

  "terraform/global"

  "helm/employee-management/templates"

  "argocd/projects"
  "argocd/applications"

  "jenkins"
)

# Create files
FILES=(
  "application/backend/main.go"
  "application/backend/go.mod"
  "application/backend/Dockerfile"

  "application/frontend/package.json"
  "application/frontend/Dockerfile"

  "terraform/environments/dev/main.tf"
  "terraform/environments/dev/variables.tf"
  "terraform/environments/dev/terraform.tfvars"

  "terraform/environments/test/main.tf"
  "terraform/environments/test/variables.tf"
  "terraform/environments/test/terraform.tfvars"

  "terraform/environments/prod/main.tf"
  "terraform/environments/prod/variables.tf"
  "terraform/environments/prod/terraform.tfvars"

  "helm/employee-management/Chart.yaml"
  "helm/employee-management/values.yaml"
  "helm/employee-management/values-dev.yaml"
  "helm/employee-management/values-test.yaml"
  "helm/employee-management/values-prod.yaml"

  "helm/employee-management/templates/namespace.yaml"
  "helm/employee-management/templates/frontend-deployment.yaml"
  "helm/employee-management/templates/frontend-service.yaml"
  "helm/employee-management/templates/backend-deployment.yaml"
  "helm/employee-management/templates/backend-service.yaml"
  "helm/employee-management/templates/ingress.yaml"
  "helm/employee-management/templates/configmap.yaml"
  "helm/employee-management/templates/serviceaccount.yaml"

  "argocd/applications/dev.yaml"
  "argocd/applications/test.yaml"
  "argocd/applications/prod.yaml"
  "argocd/app-of-apps.yaml"

  "jenkins/Jenkinsfile"
  "README.md"
)

echo "Creating project directories..."

for folder in "${FOLDERS[@]}"; do
  mkdir -p "$ROOT/$folder"
done

echo "Creating project files..."

for file in "${FILES[@]}"; do
  if [ ! -f "$ROOT/$file" ]; then
    touch "$ROOT/$file"
  fi
done

echo "=================================="
echo "Project structure created!"
echo "=================================="

# Display structure
tree "$ROOT"
