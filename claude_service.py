import anthropic

from config import Config

client = anthropic.Anthropic(api_key=Config.CLAUDE_API_KEY)


def analyze_request(customer, request_type, message):

    prompt = f"""
    Analyze business request.

    Return:

    Priority:
    Department:
    Action:
    Reply:

    Customer: {customer}
    Request Type: {request_type}
    Message: {message}
    """

    response = client.messages.create(
        model="claude-3-sonnet-20240229",
        max_tokens=1000,
        messages=[{"role":"user","content":prompt}]
    )

    return response.content[0].text