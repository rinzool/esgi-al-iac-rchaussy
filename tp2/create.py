import boto3

REGION = "eu-west-3"
PROFILE = "esgi"
BUCKET_NAME = "esgi-paris-al-m2-iac-rchaussy-tp2"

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
        Bucket='esgi-paris-al-m2-iac-rchaussy-tp2',
        CreateBucketConfiguration={
            'LocationConstraint': REGION,
            'Tags': [{'Key': k, 'Value': v} for k, v in TAGS.items()]
        },
    )

    print(response)

S3_KEY = "source_code_paris.zip"

response = s3.upload_file(
    Filename="source_code/source_code_paris.zip",
    Bucket=BUCKET_NAME,
    Key="source_code_paris.zip",
)


##########

ROLE_ARN = "arn:aws:iam::815270442346:role/EsgiAlM2LambdaRChaussyParis"

lambda_exists = False
try:
    aws_lambda.get_function(FunctionName='EsgiAlM2RChaussyTp2Paris')
    lambda_exists = True
except aws_lambda.exceptions.ResourceNotFoundException:
    lambda_exists = False

if not lambda_exists:
    response = aws_lambda.create_function(
        FunctionName='EsgiAlM2RChaussyTp2Paris',
        Runtime='python3.13',
        Role=ROLE_ARN,
        Handler='lambda_function.lambda_handler',
        Code={
            'S3Bucket': BUCKET_NAME,
            'S3Key': S3_KEY,
        },
        Tags=TAGS,
    )