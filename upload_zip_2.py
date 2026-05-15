import boto3

s3 = boto3.client("s3")

bucket_name = "node-source-5659"

s3.upload_file("app.zip", bucket_name, "app.zip")

print("ZIP Uploaded Successfully")