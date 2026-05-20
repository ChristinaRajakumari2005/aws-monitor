import boto3
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta

load_dotenv(dotenv_path='../.env')

def get_billing():
    client = boto3.client(
        'ce',
        aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
        aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
        region_name='us-east-1'
    )

    today = datetime.today()
    start = today.replace(day=1).strftime('%Y-%m-%d')
    end = today.strftime('%Y-%m-%d')

    response = client.get_cost_and_usage(
        TimePeriod={'Start': start, 'End': end},
        Granularity='MONTHLY',
        Metrics=['UnblendedCost']
    )

    amount = response['ResultsByTime'][0]['Total']['UnblendedCost']['Amount']
    unit = response['ResultsByTime'][0]['Total']['UnblendedCost']['Unit']

    return {'amount': round(float(amount), 4), 'unit': unit}

if __name__ == "__main__":
    bill = get_billing()
    print(f"Current month cost: {bill['amount']} {bill['unit']}")