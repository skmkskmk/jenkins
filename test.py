import json
def lambda_handler(event, context):
    name = event.get("name", "World") if isinstance(event, dict) else "World1"
    return {
        "statusCode": 200,
        "body": json.dumps({"message": f"Hello, {name} from Lambda!"}),
    }
