import json
import boto3
import urllib.parse
from decimal import Decimal

textract = boto3.client('textract')

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ExpenseData')


def get_kv_map(blocks):

    key_map = {}
    value_map = {}
    block_map = {}

    for block in blocks:

        block_id = block['Id']
        block_map[block_id] = block

        if block['BlockType'] == "KEY_VALUE_SET":

            if 'KEY' in block['EntityTypes']:
                key_map[block_id] = block
            else:
                value_map[block_id] = block

    return key_map, value_map, block_map


def get_text(result, blocks):

    text = ""

    if result and 'Relationships' in result:

        for rel in result['Relationships']:

            if rel['Type'] == 'CHILD':

                for child_id in rel['Ids']:

                    word = blocks[child_id]

                    if word['BlockType'] == 'WORD':
                        text += word['Text'] + " "

    return text.strip()


def get_kv_relationship(key_map, value_map, block_map):

    kvs = {}

    for key_block in key_map.values():

        value_block = None

        if 'Relationships' in key_block:

            for rel in key_block['Relationships']:

                if rel['Type'] == 'VALUE':

                    for value_id in rel['Ids']:
                        value_block = value_map[value_id]

        key = get_text(key_block, block_map)
        value = get_text(value_block, block_map)

        kvs[key] = value

    return kvs


def lambda_handler(event, context):

    bucket = event['Records'][0]['s3']['bucket']['name']
    key = urllib.parse.unquote_plus(
        event['Records'][0]['s3']['object']['key']
    )

    print("Processing file:", key)

    response = textract.analyze_document(
        Document={
            'S3Object': {
                'Bucket': bucket,
                'Name': key
            }
        },
        FeatureTypes=["FORMS"]
    )

    blocks = response['Blocks']

    key_map, value_map, block_map = get_kv_map(blocks)

    kvs = get_kv_relationship(
        key_map,
        value_map,
        block_map
    )

    print("Extracted:", kvs)

    # -------- ANOMALY DETECTION --------

    anomaly = "NO"
    reason = "Normal"
    amount = 0

    try:

        for k, v in kvs.items():

            key_lower = k.lower()

            if "total" in key_lower or "amount" in key_lower:

                if v is None or v == "":
                    continue

                clean_value = (
                    v.replace(",", "")
                    .replace("₹", "")
                    .replace("$", "")
                    .strip()
                )

                if clean_value.isdigit():
                    amount = float(clean_value)

        if amount == 0:
            anomaly = "YES"
            reason = "Amount Missing"

        elif amount > 100000:
            anomaly = "YES"
            reason = "High Amount"

    except Exception as e:

        print("Amount error:", e)
        anomaly = "YES"
        reason = "Parse Error"

    # -------- SAVE TO DYNAMODB --------

    table.put_item(
        Item={
            "InvoiceID": key,
            "InvoiceData": kvs,
            "Amount": Decimal(str(amount)),
            "Anomaly": anomaly,
            "Reason": reason
        }
    )

    print("Saved to DynamoDB")

    return {
        "statusCode": 200,
        "body": json.dumps("Invoice processed")
    }