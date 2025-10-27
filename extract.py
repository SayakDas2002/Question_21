import boto3
from io import BytesIO

# ✅ Set your bucket and file details
bucket_name = "customer-activity1"
object_key = "customers/AnanyaHebbar_Resume..pdf"   # path inside S3 bucket


# ✅ Create S3 client
s3 = boto3.client("s3")

# -----------------------------
# READ PDF DIRECTLY FROM S3
# -----------------------------
response = s3.get_object(Bucket=bucket_name, Key=object_key)
pdf_stream = BytesIO(response['Body'].read())   # in-memory file

