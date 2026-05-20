import boto3
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path='../.env')

def get_ec2_instances():
    ec2 = boto3.client(
        'ec2',
        aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
        aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
        region_name=os.getenv('AWS_DEFAULT_REGION')
    )

    response = ec2.describe_instances()
    instances = []

    for reservation in response['Reservations']:
        for instance in reservation['Instances']:
            instances.append({
                'id': instance['InstanceId'],
                'type': instance['InstanceType'],
                'state': instance['State']['Name']
            })

    return instances

if __name__ == "__main__":
    instances = get_ec2_instances()
    if instances:
        for i in instances:
            print(f"ID: {i['id']} | Type: {i['type']} | State: {i['state']}")
    else:
        print("No EC2 instances found.")