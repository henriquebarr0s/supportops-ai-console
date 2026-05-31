from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class SendEmailInput(BaseModel):
    recipient: str = Field(..., description="Customer email")
    subject: str = Field(..., description="Email subject")
    body: str = Field(..., description="Plain text email body")


class SendEmail(BaseTool):
    name: str = "send_email"
    description: str = "Simulates sending an email to the customer. In production, this would integrate with SendGrid or AWS SES."
    args_schema: Type[BaseModel] = SendEmailInput

    def _run(self, recipient: str, subject: str, body: str) -> str:
        print(f"\n{'=' * 50}")
        print("EMAIL SENT")
        print(f"To: {recipient}")
        print(f"Subject: {subject}")
        print(f"{'=' * 50}")
        print(body)
        print(f"{'=' * 50}\n")
        return f"Email successfully sent to {recipient}"
