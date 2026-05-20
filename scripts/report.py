from ec2_monitor import get_ec2_instances
from s3_monitor import get_s3_buckets
from billing_monitor import get_billing
from datetime import datetime

def print_report():
    print("=" * 50)
    print(f"  AWS MONITOR REPORT")
    print(f"  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)

    print("\n📦 EC2 INSTANCES")
    instances = get_ec2_instances()
    if instances:
        for i in instances:
            print(f"  - {i['id']} | {i['type']} | {i['state']}")
    else:
        print("  No EC2 instances found.")

    print("\n🪣 S3 BUCKETS")
    buckets = get_s3_buckets()
    if buckets:
        for b in buckets:
            print(f"  - {b['name']} | Created: {b['created']}")
    else:
        print("  No S3 buckets found.")

    print("\n💰 BILLING")
    try:
        bill = get_billing()
        print(f"  Current month cost: {bill['amount']} {bill['unit']}")
    except Exception as e:
        print(f"  Billing not available yet. Enable Cost Explorer in AWS console.")

    print("\n" + "=" * 50)

if __name__ == "__main__":
    print_report()