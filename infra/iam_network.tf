variable "vpc_id" {
  type    = string
  default = "vpc-0123456789abcdef0"
}

resource "aws_iam_role" "app_role" {
  name = "guarded-api-role"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Principal = { Service = "amazonaws.com" }
      Action    = "sts:AssumeRole"
    }]
  })
}

resource "aws_iam_policy" "read_reports" {
  name = "guarded-read-reports-only"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = "arn:aws:s3:::guarded-reports-prod/*"
    }]
  })
}

resource "aws_security_group" "app_sg" {
  name        = "guarded-app-sg"
  description = "Application tier security group"
  vpc_id      = var.vpc_id
}

resource "aws_security_group" "db_sg" {
  name        = "guarded-db-sg"
  description = "Private database tier security group"
  vpc_id      = var.vpc_id
}

resource "aws_vpc_security_group_ingress_rule" "db_from_app_only" {
  security_group_id            = aws_security_group.db_sg.id
  referenced_security_group_id = aws_security_group.app_sg.id
  ip_protocol                  = "tcp"
  from_port                    = 5432
  to_port                      = 5432
  description                  = "Allow PostgreSQL strictly from application security group"
}
