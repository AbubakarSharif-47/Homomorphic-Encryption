from flask import Flask, request, jsonify
import json
import time
import tenseal as ts
from he_utils import HomomorphicEncryptionUtils

app = Flask(__name__)

# Dictionary to store client contexts by session ID
client_contexts = {}

@app.route('/')
def index():
    return "BFV Homomorphic Encryption Server is running"

@app.route('/register_context', methods=['POST'])
def register_context():
    try:
        data = request.json
        serialized_context = data.get('context')
        
        # Deserialize the encryption context
        context = HomomorphicEncryptionUtils.deserialize_context(serialized_context)
        
        # In a real app, you'd use proper session management
        session_id = 'default'
        client_contexts[session_id] = context
        
        return jsonify({
            'status': 'success',
            'message': 'BFV Context registered successfully'
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Error registering context: {str(e)}'
        }), 500

@app.route('/compute', methods=['POST'])
def compute():
    try:
        # In a real app, you'd get the session ID from authentication
        session_id = 'default'
        context = client_contexts.get(session_id)
        
        if context is None:
            return jsonify({
                'status': 'error',
                'message': 'No context found for this session'
            }), 400
        
        # Get the request data
        data = request.json
        serialized_data = data.get('encrypted_data')
        operation = data.get('operation', 'average')
        
        # Deserialize the encrypted data
        encrypted_vector = HomomorphicEncryptionUtils.deserialize_encrypted_data(
            serialized_data, context
        )
        
        # Perform the computation
        start_time = time.time()

        if operation == 'average' or operation == 'sum':
            # For both operations, calculate the sum
            encrypted_result = encrypted_vector.sum()

        else:
            return jsonify({
                'status': 'error',
                'message': f'Unsupported operation: {operation}'
            }), 400
        
        computation_time = time.time() - start_time
    

        # Serialize the encrypted result
        serialized_result = HomomorphicEncryptionUtils.serialize_encrypted_data(encrypted_result)
        
        return jsonify({
            'status': 'success',
            'encrypted_result': serialized_result,
            'computation_time': computation_time
        })
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Error computing result: {str(e)}'
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)