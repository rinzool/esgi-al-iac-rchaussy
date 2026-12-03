import boto3
import configparser
import sys

if len(sys.argv) != 2:
    raise ValueError("Please provide the config path")

CONFIG_PATH: str = sys.argv[1] # *.cfg


config = configparser.ConfigParser()
config.read(CONFIG_PATH)

REGION = config["config"]["REGION"]
BUCKET_NAME = config["config"]["BUCKET_NAME"]
S3_KEY = config["config"]["S3_KEY"]
FILE_PATH = config["config"]["FILE_PATH"]
LAMBDA_ROLE_ARN = config["config"]["LAMBDA_ROLE_ARN"]
LAMBDA_FUNCTION_NAME = config["config"]["LAMBDA_FUNCTION_NAME"]

PROFILE = "esgi"
TAGS = {
    'school': 'esgi',
    'promotion': 'al-m2',
    'user': 'RChaussy'
}

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")
aws_lambda = session.client("lambda")


bucket_exists = False
try:
    s3.head_bucket(Bucket=BUCKET_NAME)
    bucket_exists = True
except s3.exceptions.ClientError as e:
    error_code = int(e.response['Error']['Code'])
    if error_code == 404:
        bucket_exists = False
    else:
        raise e

if not bucket_exists:
    response = s3.create_bucket(
        Bucket=BUCKET_NAME,
        CreateBucketConfiguration={
            'LocationConstraint': REGION,
            'Tags': [{'Key': k, 'Value': v} for k, v in TAGS.items()]
        },
    )

    print(response)

response = s3.upload_file(
    Filename=FILE_PATH,
    Bucket=BUCKET_NAME,
    Key=S3_KEY,
)


##########

lambda_exists = False
try:
    aws_lambda.get_function(FunctionName=LAMBDA_FUNCTION_NAME)
    lambda_exists = True
except aws_lambda.exceptions.ResourceNotFoundException:
    lambda_exists = False

if not lambda_exists:
    response = aws_lambda.create_function(
        FunctionName=LAMBDA_FUNCTION_NAME,
        Runtime='python3.13',
        Role=LAMBDA_ROLE_ARN,
        Handler='lambda_function.lambda_handler',
        Code={
            'S3Bucket': BUCKET_NAME,
            'S3Key': S3_KEY,
        },
        Tags=TAGS,
    )