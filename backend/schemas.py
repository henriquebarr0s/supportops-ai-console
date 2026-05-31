from enum import Enum
from typing import Any

from pydantic import BaseModel, EmailStr, Field


class Category(str, Enum):
    question = "QUESTION"
    bug = "BUG"
    feature = "FEATURE"
    urgent = "URGENT"


class Severity(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"


class Decision(str, Enum):
    resolve_here = "RESOLVE_HERE"
    escalate = "ESCALATE"


class TicketIn(BaseModel):
    customer: str = Field(..., examples=["Nimbus Analytics"])
    email: EmailStr | None = None
    product: str = "PlatformAnalytics Pro"
    body: str = Field(..., min_length=5)
    external_id: str | None = None


class AgentStep(BaseModel):
    agent: str
    output: dict[str, Any]
    confidence: float = Field(..., ge=0, le=1)
    next_action: str


class ProcessedTicket(BaseModel):
    ticket_id: str
    customer: str
    category: Category
    severity: Severity
    decision: Decision
    status: str
    customer_response: str
    escalation_briefing: str | None
    trace: list[AgentStep]
    sources: list[str]


class HealthResponse(BaseModel):
    status: str
    service: str
