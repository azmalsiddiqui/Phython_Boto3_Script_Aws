import boto3

rds = boto3.client('rds', region_name='us-east-1')

response = rds.describe_db_instances(
    DBInstanceIdentifier='mydb-instance'
)

endpoint = response['DBInstances'][0]['Endpoint']['Address']
port = response['DBInstances'][0]['Endpoint']['Port']

print("Endpoint:", endpoint)
print("Port:", port)