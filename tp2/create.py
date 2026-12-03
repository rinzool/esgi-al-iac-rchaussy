import boto3

REGION = "eu-west-3"
PROFILE = "esgi"
BUCKET_NAME = "esgi-paris-al-m2-iac-rchaussy-tp2"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")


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
            'Tags': [
                {
                    'Key': 'school',
                    'Value': 'esgi'
                },
                {
                    'Key': 'promotion ',
                    'Value': 'al-m2'
                },
                {
                    'Key': 'user',
                    'Value': 'RChaussy'
                }
            ]
        },
    )

    print(response)

response = s3.upload_file(
    Filename="source_code/source_code_paris.zip",
    Bucket=BUCKET_NAME,
    Key="source_code_paris.zip",
)

print(response)