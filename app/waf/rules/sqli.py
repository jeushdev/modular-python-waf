from app.waf.rules.base import BaseRule
from app.waf.models.request_context import RequestContext
from app.waf.exceptions import MaliciousRequestException
import re

class SQLInjectionRule(BaseRule):
    def __init__(self):
        super().__init__("SQL Injection Engine", "CRITICAL")
    
    def evaluate(self, context: RequestContext) -> bool:
        # A lone apostrophe or the word "select" is normal text, so require SQL context.
        sqli_pattern = (
            r"'\s*(or|and)\b|\b(or|and)\b\s+'?\d+'?\s*=\s*'?\d+"
            r"|'\s*(--|#|;)|--\s*$|\bunion\b\s+(all\s+)?select\b"
            r"|\bselect\b[\s\S]+\bfrom\b|;\s*(drop|delete|insert|update)\b"
        )
        for value in context.inputs.values():
            if re.search(sqli_pattern, value, re.IGNORECASE):
                raise MaliciousRequestException(
                    rulename=self.name,
                    severity=self.severity,
                    payload=value
                )
        return False
