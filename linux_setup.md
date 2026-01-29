Linux Setup for Containerized Deployment on Cloud

Prerequisites
- A Linux server (Ubuntu 20.04/22.04 or similar)
- Root or sudo access

1) Update and install basics
```
sudo apt-get update
sudo apt-get upgrade -y
sudo apt-get install -y curl ca-certificates gnupg lsb-release git unzip build-essential
```

2) Docker installation
```
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://packages.docker.com/apt-repo inits-charts main" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-desktop-plugin
sudo usermod -aG docker $USER
newgrp docker
```

3) Jenkins installation
```
curl -fsSL https://pkg.jenkins.io/debian-stable/jenkins.io.key | sudo apt-key add -
sudo sh -c 'echo deb https://pkg.jenkins.io/debian-stable binary/ > /etc/apt/sources.list.d/jenkins.list'
sudo apt-get update
sudo apt-get install -y openjdk-11-jdk
sudo apt-get install -y jenkins
sudo systemctl start jenkins
sudo systemctl enable jenkins
```

4) kubectl installation
```
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl
```

5) Terraform installation
```
curl -fsSL https://apt.releases.hashicorp.com/gpg | sudo gpg --dearmor -o /usr/share/keyrings/hashicorp-archive-keyring.gpg
echo "deb [signed-by=/usr/share/keyrings/hashicorp-archive-keyring.gpg] https://apt.releases.hashicorp.com $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/hashicorp.list
sudo apt-get update
sudo apt-get install -y terraform
```

6) Git
```
sudo apt-get install -y git
```

7) AWS CLI (to manage EKS)
```
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
```

8) Optional: configure SSH access to cloud VMs if needed

Validation
- Run: docker --version, kubectl version --client, terraform version, jenkins --version
