import boto3
from datetime import datetime

rds = boto3.client('rds', region_name='us-east-1')

snapshot_id = f"mydb-snapshot-{datetime.now().strftime('%Y%m%d%H%M%S')}"

response = rds.create_db_snapshot(
    DBSnapshotIdentifier=snapshot_id,
    DBInstanceIdentifier='mydb-instance'
)

print(f"Snapshot creation started: {snapshot_id}")