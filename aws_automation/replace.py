import boto3

# Create IAM client
iam = boto3.client('iam')

# Update a user name
iam.update_user(
    UserName='azmalsiddiqui2',
    NewUserName='roselilly'
)

print(response)