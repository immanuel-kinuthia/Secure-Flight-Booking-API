module "eks" {
    source = "terraform-aws-modules/eks/aws"
    cluster_name = "flight-eks"
    cluster_version = "1.29"
    subnet_ids = var.subnets
    vpc_id = var.vpc_id
}