from dataclasses import dataclass



@dataclass
class AuthEvent:
    timestamp: str
    username: str
    source_ip: str
    result: str
    service: str

    def __str__(self) -> str:
        return f"{self.timestamp} {self.username} {self.source_ip} {self.result} {self.service}"


@dataclass
class Alert:
    rule_id: str
    subject: str
    severity: str
    reason: str
    evidence: list[AuthEvent]

    def __str__(self) -> str:
        return f"[{self.severity}] {self.rule_id} | subject={self.subject} | {self.reason} | evidence: {len(self.evidence)} event(s)"