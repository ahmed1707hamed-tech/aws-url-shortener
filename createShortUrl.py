import json
import boto3
import string
import random
import time
from botocore.exceptions import ClientError
from boto3.dynamodb.conditions import Attr

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('urls')

CHARS = string.ascii_letters + string.digits
SHORT_LEN = 6
MAX_TRIES = 5

def generate_short_code(length=SHORT_LEN):
    return ''.join(random.choice(CHARS) for _ in range(length))

def lambda_handler(event, context):
    # Parse body
    try:
        body = json.loads(event.get("body") or "{}")
    except:
        return {"statusCode": 400, "body": json.dumps({"error": "Invalid JSON"})}

    original_url = body.get("url")
    if not original_url:
        return {"statusCode": 400, "body": json.dumps({"error": "Field 'url' is required"})}

    # Try to generate unique short code + write to DynamoDB
    for _ in range(MAX_TRIES):
        short_code = generate_short_code()

        try:
            table.put_item(
                Item={
                    "shortCode": short_code,
                    "originalURL": original_url,
                    "createdAt": int(time.time())
                },
                ConditionExpression=Attr('shortCode').not_exists()
            )
            break  # success!

        except ClientError as e:
            if e.response['Error']['Code'] == "ConditionalCheckFailedException":
                # Collision — generate a new short code
                continue
            else:
                raise

    else:
        return {"statusCode": 500, "body": json.dumps({"error": "Failed to generate short code"})}

    # Replace YOUR-API-DOMAIN when API Gateway is ready
    short_url = f"https://8dpmoc22e4.execute-api.us-east-1.amazonaws.com/prod/{short_code}"

    return {
        "statusCode": 200,
        "body": json.dumps({
            "shortCode": short_code,
            "shortURL": short_url,
            "originalURL": original_url
        })
    }