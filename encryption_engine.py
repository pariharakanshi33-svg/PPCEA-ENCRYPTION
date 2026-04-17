import hashlib
import hmac

class EncryptionEngine:
    @staticmethod
    def strong_hash(data):
        """High sensitivity: SHA-256 Hashing"""
        return hashlib.sha256(str(data).encode()).hexdigest()

    @staticmethod
    def lightweight_xor(data, key=123):
        """Low sensitivity: XOR Cipher (Lightweight)"""
        try:
            # Handle float/int conversion for simple demonstration
            val = int(float(data))
            return str(val ^ key)
        except (ValueError, TypeError):
            # Fallback for strings
            return "".join(chr(ord(c) ^ key) for c in str(data))

    @staticmethod
    def priority_encrypt(cluster_name, cluster_data):
        """Unified interface for priority-based encryption"""
        results = {}
        if cluster_name == "High":
            for k, v in cluster_data.items():
                results[k] = EncryptionEngine.strong_hash(v)
        else:
            for k, v in cluster_data.items():
                results[k] = EncryptionEngine.lightweight_xor(v)
        return results
