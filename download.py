import boto3

s3 = boto3.client('s3')

bucket_name = "my-python-project-bucketabc"

s3.download_file(
    bucket_name,
    "sample.txt",
    "downloaded_sample.txt"
)

print("File Downloaded")