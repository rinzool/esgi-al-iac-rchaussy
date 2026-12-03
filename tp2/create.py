import boto3

REGION = "eu-west-3"
PROFILE = "esgi"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")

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