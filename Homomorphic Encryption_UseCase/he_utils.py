
import pickle
import base64
import numpy as np
import tenseal as ts

class HomomorphicEncryptionUtils:
    @staticmethod
    def serialize_encrypted_data(encrypted_vector):
        """Serialize encrypted vector to base64 string for HTTP transmission"""
        serialized = encrypted_vector.serialize()
        return base64.b64encode(serialized).decode('utf-8')
    
    @staticmethod
    def deserialize_encrypted_data(serialized_data, context):
        """Deserialize base64 string back to encrypted vector"""
        decoded = base64.b64decode(serialized_data.encode('utf-8'))
        return ts.bfv_vector_from(context, decoded)
    
    @staticmethod
    def serialize_context(context):
        """Serialize encryption context to base64 string"""
        serialized = context.serialize()
        return base64.b64encode(serialized).decode('utf-8')
    
    @staticmethod
    def deserialize_context(serialized_context):
        """Deserialize base64 string back to encryption context"""
        decoded = base64.b64decode(serialized_context.encode('utf-8'))
        return ts.context_from(decoded)
