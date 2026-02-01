resource "aws_db_instance" "postgres" {
    engine = "postgres"
    instance_class = "db.t3.micro"
    allocated_storage = 20
    username = var.db_user
    password = var.db_pass
}