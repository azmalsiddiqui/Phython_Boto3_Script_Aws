import boto3

rds = boto3.client(
    "rds",
    region_name="us-east-1"
)

response = rds.start_export_task(
    ExportTaskIdentifier="mydb-snapshot-20261210231531",
    SourceArn="arn:aws:rds:us-east-1:371114259429:snapshot:mydb-snapshot-20261210231531",
    S3BucketName="azmal-s3-test-bucket86",
    IamRoleArn="arn:aws:iam::371114259429:role/rds-s3-export-role",
    KmsKeyId="arn:aws:kms:us-east-1:371114259429:key/8d5bb206-6b84-4b3f-ba13-a7c0d13b423d"
)

print(response["Status"])