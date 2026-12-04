resource "aws_iam_role" "EsgiAlM2LambdaRChaussyTp3Exo1" {
  name = "EsgiAlM2LambdaRChaussyTp3Exo1"

  # Terraform's "jsonencode" function converts a
  # Terraform expression result to valid JSON syntax.
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Sid    = ""
        Principal = {
          Service = "lambda.amazonaws.com"
        }
      },
    ]
  })

  tags = {
    school    = "esgi",
    promotion = "al-m2",
    user      = "RChaussy",
  }
}
