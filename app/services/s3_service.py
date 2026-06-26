import boto3
from uuid import uuid4

s3 = boto3.client(
    "s3",
    aws_access_key_id="YOUR_KEY",
    aws_secret_access_key="YOUR_SECRET",
    region_name="ap-south-1"
)

BUCKET = "veera-ai-images"

def upload_file(file_bytes):
    filename = f"{uuid4()}.jpg"

    s3.put_object(
        Bucket=BUCKET,
        Key=filename,
        Body=file_bytes,
        ContentType="image/jpeg"
    )

    return f"https://{BUCKET}.s3.amazonaws.com/{filename}"