class BrokenAccessControlRule:
    def __init__(self):
        self.name = "Broken Access Control"
        self.description = "Detects broken access control vulnerabilities in web applications."
    
    def evaluate(self, request):
        # Logic to evaluate the request for broken access control
        # This is a placeholder for actual detection logic
        if self.is_access_denied(request):
            return {
                "vulnerability": self.name,
                "description": self.description,
                "severity": "high",
                "evidence": "Access was granted to a resource that should be restricted."
            }
        return None

    def is_access_denied(self, request):
        # Placeholder for logic to check if access should be denied
        # This should include checks against user roles, permissions, etc.
        return False  # Change this based on actual logic

# Example usage
# rule = BrokenAccessControlRule()
# result = rule.evaluate(request)
# if result:
#     print(result)