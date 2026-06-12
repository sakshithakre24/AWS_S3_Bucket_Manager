import boto3

s3 = boto3.client('s3')

bucket = "my-python-project-bucketabc"

while True:

    print("\n1. List Buckets")
    print("2. Upload File")
    print("3. Download File")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        response = s3.list_buckets()

        for b in response['Buckets']:
            print(b['Name'])

    elif choice == "2":

        file = input("Enter filename: ")

        s3.upload_file(file, bucket, file)

        print("Uploaded Successfully")

    elif choice == "3":

        file = input("Enter filename: ")

        s3.download_file(bucket, file, "downloaded_" + file)

        print("Downloaded Successfully")

    elif choice == "4":

        break