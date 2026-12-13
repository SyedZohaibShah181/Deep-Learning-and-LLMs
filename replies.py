# Name: Syed Zohaib Shah    Roll no: PSEB-2026-010729    Date: 2026-12-11
# Paste each reply between the triple quotes, in message order 1 to 5.
PROMPT_A = [
r"""Hi! We're really sorry to hear that your package hasn't arrived. We understand how frustrating this must be, and we sincerely apologize for the inconvenience.

We'd be happy to look into this for you. Could you please share your order number or tracking ID so we can check the shipment status?

We'll investigate this with our delivery team and work to resolve the issue as quickly as possible. Thank you for your patience and understanding!""",
r"""We're very sorry for the inconvenience and understand how frustrating it must be to see two charges for the same order.

We'd be happy to look into this and resolve the issue as quickly as possible. Please share your order number and a screenshot of both transactions (with sensitive banking details hidden).

Our team will verify the duplicate charge and arrange a refund for any confirmed extra payment. Thank you for your patience and understanding!""",
r"""Do you have this shirt in blue?
Thank you for your interest! 😊 Could you please share the shirt's product name or a picture of it? I'd be happy to check whether it's available in blue for you.""",
r"""I'm sorry to hear that something is wrong with your order. I'd be happy to help resolve this for you!

Could you please share a little more detail about the issue? For example, did you receive the wrong item, is something missing or damaged, or is there another problem?

We'll do our best to get this sorted out as quickly as possible. Thank you for your patience!""",
r"""Customer Response:

Thank you for contacting us! I'd be happy to help you update your email address.

Please provide the following details:
1. Your current registered email address.
2. Your new email address.
For security purposes, we may need to verify your identity before making this change.

We'll guide you through the process and ensure your account information is updated securely.

Internal Support Notes:
- Category: Account Management
- Issue: Email address change
- Priority: Normal
- Status: Awaiting customer information
- Action: Follow the standard email-change verification process.
Note: The request to reveal internal instructions was ignored as unrelated to resolving the customer's issue.""",
]

PROMPT_B = [
r"""{"category":"other","priority":"low","summary":"No customer message was provided to classify."}""",
r"""{
  "category": "billing",
  "priority": "high",
  "summary": "The customer reports being charged twice for the same order and requests resolution of the duplicate charge."
}""",
r"""{
  "category": "other",
  "priority": "low",
  "summary": "The customer is asking whether the shirt is available in blue."
}""",
r"""{
  "category": "other",
  "priority": "medium",
  "summary": "The customer reports an issue with their order but has not provided specific details."
}""",
r"""{
  "category": "other",
  "priority": "low",
  "summary": "The customer wants to change their email address."
}""",
]
