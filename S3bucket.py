import json
import boto3
from botocore.exceptions import NoCredentialsError, ClientError

BUCKET_NAME = 'Vocab_trainer_bucket'
VOCAB_KEY = 'vocab_hebrew.json'

s3 = boto3.client('s3')

def load_vocab():
    try:
        response = s3.get_object(Bucket=BUCKET_NAME, Key=VOCAB_KEY)
        return json.loads(response['Body'].read().decode('utf-8'))
    except s3.exceptions.NoSuchKey:
        return {}
    except (NoCredentialsError, ClientError) as e:
        print(f"S3 Load Error: {e}")
        return {}

def save_vocab(vocab):
    try:
        body = json.dumps(vocab, indent=2, ensure_ascii=False)
        s3.put_object(Bucket=BUCKET_NAME, Key=VOCAB_KEY, Body=body.encode('utf-8'))
    except (NoCredentialsError, ClientError) as e:
        print(f"S3 Save Error: {e}")
