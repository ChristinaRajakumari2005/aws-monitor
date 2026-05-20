import boto3
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path='../.env')

def get_s3_buckets():
    s3 = boto3.client(
        's3',
        aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
        aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
        region_name=os.getenv('AWS_DEFAULT_REGION')
    )

    response = s3.list_buckets()
    buckets = []

    for bucket in response['Buckets']:
        buckets.append({
            'name': bucket['Name'],
            'created': bucket['CreationDate'].strftime('%Y-%m-%d')
        })

    return buckets

if __name__ == "__main__":
    buckets = get_s3_buckets()
    if buckets:
        for b in buckets:
            print(f"Bucket: {b['name']} | Created: {b['created']}")
    else:
        print("No S3 buckets found.")