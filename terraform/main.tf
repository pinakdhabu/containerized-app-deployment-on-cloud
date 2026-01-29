provider "aws" {
  region = var.aws_region
}

// Create a VPC and subnets for the EKS cluster
module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "3.14.0"

  name = "internship-vpc"
  cidr = "10.0.0.0/16"

  azs             = ["${var.aws_region}a", "${var.aws_region}b"]
  private_subnets = ["10.0.1.0/24", "10.0.2.0/24"]
  public_subnets  = ["10.0.101.0/24", "10.0.102.0/24"]

  enable_nat_gateway = true
  single_nat_gateway = true

  enable_dns_hostnames = true
  enable_dns_support   = true
}

// EKS cluster
module "eks" {
  source  = "terraform-aws-modules/eks/aws"
  version = "18.0.0"

  cluster_name    = var.cluster_name
  cluster_version = "1.26"

  vpc_id  = module.vpc.vpc_id
  subnets = module.vpc.private_subnets

  subnet_ids = module.vpc.private_subnets

  node_groups = {
    eks_nodes = {
      desired_capacity = 2
      min_capacity     = 1
      max_capacity     = 3
      instance_type    = "t3.medium"
    }
  }

  manage_iam_role              = true
  write_kubeconfig_in_provider = true
  kubeconfig_path              = "${path.module}/../../kubeconfig"
}

output "eks_cluster_endpoint" {
  value = module.eks.cluster_endpoint
}

output "eks_cluster_name" {
  value = module.eks.cluster_name
}

output "eks_cluster_version" {
  value = module.eks.cluster_version
}
