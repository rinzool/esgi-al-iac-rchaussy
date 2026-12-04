# Package the Lambda function code
data "archive_file" "EsgiAlM2RChaussyTp3Exo1" {
  type        = "zip"
  source_file = "${path.module}/app.py"
  output_path = "${path.module}/app.zip"
}

# Lambda function
resource "aws_lambda_function" "EsgiAlM2RChaussyTp3Exo1" {
  filename      = data.archive_file.EsgiAlM2RChaussyTp3Exo1.output_path
  function_name = "EsgiAlM2RChaussyTp3Exo1"
  role          = aws_iam_role.EsgiAlM2LambdaRChaussyTp3Exo1.arn
  handler       = "app.handler"
  code_sha256   = data.archive_file.EsgiAlM2RChaussyTp3Exo1.output_base64sha256

  runtime = "python3.13"

  environment {
    variables = {
      ENVIRONMENT = "production"
      LOG_LEVEL   = "info"
    }
  }

  tags = {
    Environment = "production"
    Application = "EsgiAlM2RChaussyTp3Exo1"
    school = "esgi",
    promotion = "al-m2",
    user = "RChaussy",
  }
}
