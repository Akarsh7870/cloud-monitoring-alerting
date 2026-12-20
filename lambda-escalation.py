"""CloudWatch alarm -> Lambda -> SNS/Slack escalation with a plain-language summary."""
import json, boto3
sns = boto3.client("sns")
def handler(event, context):
    for r in event["Records"]:
        msg = json.loads(r["Sns"]["Message"])
        text = f"ALARM: {msg.get('AlarmName')} — {msg.get('AlarmDescription','')} State: {msg.get('NewStateValue')}"
        sns.publish(TopicArn="arn:aws:sns:eu-west-1:ACCOUNT:oncall", Message=text, Subject="Cloud monitoring alert")
    return {"ok": True}
