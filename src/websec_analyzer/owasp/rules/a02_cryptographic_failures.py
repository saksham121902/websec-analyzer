class CryptographicFailuresRule:
    def __init__(self):
        self.description = "Detects cryptographic failures in the application."
    
    def check_encryption_strength(self, encryption_algorithm):
        weak_algorithms = ['MD5', 'SHA1', 'RC4']
        if encryption_algorithm in weak_algorithms:
            return "Weak encryption algorithm detected: {}".format(encryption_algorithm)
        return None
    
    def check_key_management(self, key_storage):
        if key_storage == "hardcoded":
            return "Insecure key management: keys are hardcoded."
        return None
    
    def analyze(self, target):
        findings = []
        
        # Example checks
        encryption_algorithm = target.get('encryption_algorithm')
        key_storage = target.get('key_storage')
        
        encryption_issue = self.check_encryption_strength(encryption_algorithm)
        if encryption_issue:
            findings.append(encryption_issue)
        
        key_management_issue = self.check_key_management(key_storage)
        if key_management_issue:
            findings.append(key_management_issue)
        
        return findings