# Containerized Application Deployment on Cloud

Complete internship-ready project that wires Git, Docker, Jenkins, Kubernetes, and Terraform to deploy a containerized app on a Linux cloud VM cluster.

## 1) Project overview
- Core objective: Code in GitHub triggers a Jenkins CI/CD pipeline to build a Docker image, push to DockerHub, provision cloud infrastructure with Terraform (AWS), and deploy to a Kubernetes cluster running on Linux.
- Tech stack: Linux, Git/GitHub, Docker, Jenkins, Kubernetes, Terraform, with AWS EKS as the cloud Kubernetes provider.

## 2) Project structure
- app/
  - main.py               # Flask app entry point
  - requirements.txt      # Python dependencies
  - test_app.py           # Basic unit tests for the app
  - __init__.py            # Package marker
- Dockerfile (inside app/)
- Jenkinsfile               # Declarative CI/CD pipeline
- terraform/
  - main.tf                  # Terraform main config (VPC + EKS)
  - variables.tf             # Terraform variables
  - outputs.tf               # Terraform outputs
- k8s/
  - deployment.yaml          # Kubernetes Deployment manifest
  - service.yaml             # Kubernetes Service manifest (LoadBalancer)
- README.md                  # This file
- .gitignore

Note: Replace placeholders like your-dockerhub-username with your actual DockerHub account name in the repository. See Execution Guide for details.

## 3) Docker details
- Dockerfile (app/Dockerfile): builds the Flask app image and exposes port 5000.
- Build and run commands:
  - docker build -t <your-dockerhub-username>/intern-app:latest -f app/Dockerfile .
  - docker run -p 5000:5000 <your-dockerhub-username>/intern-app:latest
- Image push: docker push <your-dockerhub-username>/intern-app:latest

## 4) Jenkins CI/CD pipeline
- Jenkinsfile is a declarative pipeline with stages:
  1. Checkout
  2. Build (Python env + install deps)
  3. Test (pytest against app/test_app.py)
  4. Docker Build (image tagging with BUILD_NUMBER)
  5. Docker Push (publish to DockerHub)
  6. Terraform Init & Apply (provision AWS VPC + EKS cluster)
  7. Kubernetes Deploy (update kubeconfig, push new image to cluster)
- Credentials required in Jenkins:
  - dockerhub: DockerHub credentials (username/password)
  - aws-access-key-id and aws-secret-access-key: AWS IAM credentials with permissions to manage EKS (and VPC)

## 5) Terraform (infrastructure as code)
- terraform/main.tf: builds a VPC and an AWS EKS cluster with 2 worker nodes.
- terraform/variables.tf: AWS region and cluster name inputs.
- terraform/outputs.tf: exposes EKS endpoint/name for downstream tasks.
- After apply, the Terraform output exposes the EKS cluster name that Jenkins uses to fetch kubeconfig.

## 6) Kubernetes manifests
- k8s/deployment.yaml: 2 replicas of the intern-app container, port 5000.
- k8s/service.yaml: LoadBalancer service to expose app publicly.
- The deployment uses image: your-dockerhub-username/intern-app:<BUILD_NUMBER> to pick up the latest image built by Jenkins.

## 7) Linux setup (server prerequisites)
- Install Docker, Jenkins, kubectl, Terraform, and Git on Linux servers.
- See linux_setup.md section for a concrete, step-by-step guide (below in Execution Guide).

## 8) Execution guide
- Local setup:
  - Clone the repo; ensure DockerHub and AWS credentials are prepared for Jenkins.
- Cloud setup (AWS):
  - Use Terraform to provision VPC + EKS cluster (terraform/ directory).
- Terraform execution:
  - Initialize and apply: terraform init; terraform apply -auto-approve (in terraform/ directory).
- Jenkins configuration:
  - Create a new Freestyle/Multibranch pipeline that points to the repository and uses the provided Jenkinsfile.
  - Add credentials: DockerHub, AWS access keys as described above.
- GitHub webhook setup:
  - Configure webhook to call Jenkins on push to trigger the pipeline.
- Kubernetes deployment:
  - After build, Jenkins updates kubeconfig and deploys the image to the EKS cluster.
- Final testing:
  - Access the public LoadBalancer URL from the Kubernetes service to verify the app returns the expected message.

## 9) Architecture flow
- Developer pushes code to GitHub -> Jenkins polls/receives webhook -> Jenkins builds Docker image -> pushes to DockerHub -> Terraform provisions AWS VPC + EKS -> kubectl deploys updated image to cluster -> Public endpoint serves the app.

## 10) Common errors & fixes
- Registry login failures: ensure DockerHub credentials are correct in Jenkins and use a valid DockerHub account.
- Terraform/auth failures: ensure AWS credentials have proper permissions (EC2, EKS, VPC, IAM).
- Kubernetes issues: ensure kubectl context is updated; cluster is in Ready state; image is accessible publicly in DockerHub.

## 11) Final verification checklist
- Code in GitHub repository is clean and builds locally.
- Jenkins is configured with required credentials and a working webhook.
- Terraform creates an EKS cluster and kubectl can access it from Jenkins.
- Public URL is accessible and returns the required content.

Replace placeholders with your real values and follow the steps in the Execution Guide to run this portfolio project.
