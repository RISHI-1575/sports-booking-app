import hashlib

class Blockchain:
    def hash(self, data):
        return hashlib.sha256(data.encode()).hexdigest()
