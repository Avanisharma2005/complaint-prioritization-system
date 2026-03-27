import json
import boto3
from datetime import datetime

# Initialize DynamoDB client
dynamodb = boto3.client('dynamodb')

def lambda_handler(event, context):
    try:
        # Parse request body
        body = json.loads(event.get('body', '{}'))
        title = body.get('title', '')
        description = body.get('description', '')

        # Determine priority
        text = (title + " " + description).lower()
        priority = "LOW"

        if "fire" in text or "injury" in text or "danger" in text:
            priority = "HIGH"
        elif "wifi" in text or "water" in text or "electricity" in text:
            priority = "MEDIUM"

        # Prepare DynamoDB item
        dynamodb.put_item(
            TableName='Complaints_table',
            Item={
                'ComplaintsId': {'S': str(int(datetime.now().timestamp() * 1000))},
                'title': {'S': title},
                'description': {'S': description},
                'priority': {'S': priority},
                'timestamp': {'S': datetime.utcnow().isoformat()}
            }
        )

        # Return success response
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'message': 'Complaint processed',
                'priority': priority
            })
        }

    except Exception as e:
        print("Error:", str(e))
        return {
            'statusCode': 500,
            'headers': {
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'error': str(e)
            })
        }