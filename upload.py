import boto3

s3 = boto3.client('s3')

bucket_name = "my-python-project-bucketabc"

file_name = "sample.txt"

s3.upload_file(
    file_name,
    bucket_name,
    file_name
)

print("File Uploaded Successfully")