pipeline {
  agent any
environment {
    IMAGE_NAME = "intern-app"
    CLUSTER_NAME = "internship-eks"
    AWS_REGION = "us-east-1"
  }
  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }

    stage('Build') {
      steps {
        sh 'python3 -m venv venv || true'
        sh '. venv/bin/activate; pip install -r app/requirements.txt'
      }
    }

    stage('Test') {
      steps {
        // Run a lightweight unit test against the Flask app
        sh '. venv/bin/activate; pytest app/test_app.py -q'
      }
    }

    stage('Docker Build') {
      steps {
        script {
          def imgTag = "${BUILD_NUMBER}"
          // Use your DockerHub username here (replace with your own in README)
          def registry = "your-dockerhub-username/intern-app"
          withCredentials([usernamePassword(credentialsId: 'dockerhub', usernameVariable: 'DOCKERHUB_USERNAME', passwordVariable: 'DOCKERHUB_PASSWORD')]) {
            sh "docker login -u $DOCKERHUB_USERNAME -p $DOCKERHUB_PASSWORD"
            sh "docker build -t ${registry}:${BUILD_NUMBER} -f app/Dockerfile ."
          }
        }
      }
    }

    stage('Docker Push') {
      steps {
        withCredentials([usernamePassword(credentialsId: 'dockerhub', usernameVariable: 'DOCKERHUB_USERNAME', passwordVariable: 'DOCKERHUB_PASSWORD')]) {
          sh "docker login -u $DOCKERHUB_USERNAME -p $DOCKERHUB_PASSWORD"
          sh "docker push your-dockerhub-username/intern-app:${BUILD_NUMBER}"
        }
      }
    }

    stage('Terraform Init & Apply') {
      steps {
        withCredentials([
          string(credentialsId: 'aws-access-key-id', variable: 'AWS_ACCESS_KEY_ID'),
          string(credentialsId: 'aws-secret-access-key', variable: 'AWS_SECRET_ACCESS_KEY')
        ]) {
          withEnv(["AWS_ACCESS_KEY_ID=${AWS_ACCESS_KEY_ID}", "AWS_SECRET_ACCESS_KEY=${AWS_SECRET_ACCESS_KEY}"]) {
            dir('terraform') {
              sh 'terraform init'
              sh 'terraform apply -auto-approve'
            }
          }
        }
      }
    }

    stage('Kubernetes Deploy') {
      steps {
        withCredentials([
          string(credentialsId: 'aws-access-key-id', variable: 'AWS_ACCESS_KEY_ID'),
          string(credentialsId: 'aws-secret-access-key', variable: 'AWS_SECRET_ACCESS_KEY')
        ]) {
          withEnv(["AWS_ACCESS_KEY_ID=${AWS_ACCESS_KEY_ID}", "AWS_SECRET_ACCESS_KEY=${AWS_SECRET_ACCESS_KEY}"]) {
            sh 'aws eks update-kubeconfig --region ${AWS_REGION} --name ${CLUSTER_NAME}'
            sh 'kubectl set image deployment/intern-app intern-app=your-dockerhub-username/intern-app:${BUILD_NUMBER} --record'
            sh 'kubectl rollout status deployment/intern-app'
          }
        }
      }
    }
  }
}
