import boto3

rds = boto3.client("rds", region_name="us-east-1")

response = rds.describe_db_snapshots(
    DBSnapshotIdentifier="mydb-snapshot-20261210231531"
)

print(response["DBSnapshots"][0]["DBSnapshotArn"])