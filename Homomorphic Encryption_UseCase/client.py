from flask import Flask, render_template, request, jsonify
import requests
import json
import tenseal as ts
from he_utils import HomomorphicEncryptionUtils

app = Flask(__name__)

# Global variable to store the encryption context
context = None

@app.route('/')
def index():
    return render_template('client_index.html')

@app.route('/initialize', methods=['POST'])
def initialize_encryption():
    global context
    
    # Set up the encryption parameters for BFV scheme using updated API
    context = ts.context(
        ts.SCHEME_TYPE.BFV,
        poly_modulus_degree=8192,
        plain_modulus=1032193
    )
    
    # Generate keys
    context.generate_galois_keys()
    context.generate_relin_keys()
    
    # Serialize the context for sharing with the server
    serialized_context = HomomorphicEncryptionUtils.serialize_context(context)
    
    # Share the context with the server
    server_url = request.form.get('server_url', 'http://localhost:5001')
    response = requests.post(
        f"{server_url}/register_context",
        json={'context': serialized_context}
    )
    
    if response.status_code == 200:
        return jsonify({
            'status': 'success',
            'message': 'BFV Encryption initialized and context shared with server'
        })
    else:
        return jsonify({
            'status': 'error',
            'message': 'Failed to share context with server'
        }), 500

@app.route('/process', methods=['POST'])
def process_data():
    global context
    
    if context is None:
        return jsonify({
            'status': 'error',
            'message': 'Encryption not initialized'
        }), 400
    
    # Get the data from the form
    data_str = request.form.get('data', '')
    server_url = request.form.get('server_url', 'http://localhost:5001')
    operation = request.form.get('operation', 'average')
    
    try:
        # Parse the data - convert to integers for BFV
        data = [int(float(x.strip())) for x in data_str.split(',')]
        
        # Calculate the true result for verification
        if operation == 'average':
            true_result = sum(data) / len(data)
        elif operation == 'sum':
            true_result = sum(data)
        else:
            return jsonify({
                'status': 'error',
                'message': f'Unsupported operation: {operation}'
            }), 400
        
        print("Data to encrypt:", data)
        print("True result:", true_result)
        
        # Encrypt the data using updated API
        encrypted_vector = ts.bfv_vector(context, data)
        serialized_data = HomomorphicEncryptionUtils.serialize_encrypted_data(encrypted_vector)
        
        print("Serialized encrypted data:", serialized_data)
        
        # Send the encrypted data to the server
        response = requests.post(
            f"{server_url}/compute",
            json={
                'encrypted_data': serialized_data,
                'operation': operation,
                'length': len(data)  # Send length for average calculation
            }
        )
        
        if response.status_code == 200:
            # Deserialize and decrypt the result
            serialized_result = response.json().get('encrypted_result')
            encrypted_result = HomomorphicEncryptionUtils.deserialize_encrypted_data(
                serialized_result, context
            )
            decrypted_result = encrypted_result.decrypt()
            
            # Convert the result back to float
            final_result = decrypted_result[0] 
            if operation == 'average':
                # The server returns the sum, so we calculate the average here
                final_result = final_result / len(data)
            
            print("Decrypted result:", decrypted_result)
            print("Final result after scaling:", final_result)
            
            return jsonify({
                'status': 'success',
                'decrypted_result': final_result,
                'true_result': true_result,
                'difference': abs(final_result - true_result),
                'scale_factor': 0
            })
        else:
            return jsonify({
                'status': 'error',
                'message': 'Failed to get result from server'
            }), 500
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Error processing data: {str(e)}'
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
