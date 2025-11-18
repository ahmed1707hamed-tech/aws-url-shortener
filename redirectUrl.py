import json
import boto3
from botocore.exceptions import ClientError

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('urls')

def lambda_handler(event, context):
    # API Gateway هيبعت shortCode جوّه pathParameters
    short_code = None
    if event.get("pathParameters"):
        short_code = event["pathParameters"].get("shortCode")

    if not short_code:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "shortCode path parameter is required"})
        }

    try:
        response = table.get_item(Key={"shortCode": short_code})
    except ClientError:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": "DynamoDB error"})
        }

    item = response.get("Item")
    if not item:
        return {
            "statusCode": 404,
            "body": json.dumps({"error": "Short URL not found"})
        }

    original_url = item.get("originalURL")

    return {
        "statusCode": 301,
        "headers": {
            "Location": original_url
        },
        "body": ""
    }