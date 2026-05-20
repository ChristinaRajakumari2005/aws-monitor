# AWS Monitor 🖥️

A Python tool that automatically monitors your AWS infrastructure and generates a clean report.

## What it does
- Checks all running EC2 instances
- Lists all S3 buckets
- Shows current month's billing cost

## Tech Stack
- Python
- boto3 (AWS SDK)
- python-dotenv

## Setup

1. Clone the repo
2. Install dependencies:
   pip install boto3 python-dotenv
3. Create a `.env` file:
   AWS_ACCESS_KEY_ID=your_key
   AWS_SECRET_ACCESS_KEY=your_secret
   AWS_DEFAULT_REGION=ap-south-1
4. Run the report:
   cd scripts
   python report.py

## Sample Output
==================================================
  AWS MONITOR REPORT
  2026-05-20 16:02:14
==================================================
📦 EC2 INSTANCES
  No EC2 instances found.
🪣 S3 BUCKETS
  No S3 buckets found.
💰 BILLING
  Current month cost: 0.0 USD
==================================================
``