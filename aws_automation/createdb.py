import boto3

rds = boto3.client('rds', region_name='us-east-1')

response = rds.create_db_instance(
    DBName='mydatabase',
    DBInstanceIdentifier='mydb-instance',
    AllocatedStorage=20,
    DBInstanceClass='db.t3.micro',
    Engine='mysql',
    MasterUsername='admin',
    MasterUserPassword='MyPassword123!',
    PubliclyAccessible=False,
    BackupRetentionPeriod=7,
    StorageType='gp3'
)

print("RDS creation initiated")
print(response['DBInstance']['DBInstanceIdentifier'])