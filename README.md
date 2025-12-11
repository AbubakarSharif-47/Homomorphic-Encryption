# Homomorphic Encryption Use Case: Secure Data Aggregation

This project demonstrates a practical implementation of **Homomorphic Encryption (HE)** using the [TenSEAL](https://github.com/OpenMined/TenSEAL) library (a wrapper for Microsoft SEAL). It showcases a client-server architecture where sensitive data is encrypted by the client, processed by the server while still encrypted, and the result is decrypted only by the client.

## 🔒 Overview

In traditional cloud computing, data must be decrypted before it can be processed, creating a potential vulnerability. Homomorphic Encryption allows computations to be performed directly on encrypted data.

This application implements the **BFV (Brakerski/Fan-Vercauteren)** scheme, which is optimized for integer arithmetic.

**Workflow:**
1.  **Client** generates keys (Public, Secret, Relin, Galois).
2.  **Client** shares the *Public Context* (no secret keys) with the **Server**.
3.  **Client** encrypts a list of numbers (vectors) and sends them to the **Server**.
4.  **Server** performs mathematical operations (Sum/Average) on the ciphertext.
    *   *Note: The server never sees the actual numbers.*
5.  **Server** returns the encrypted result to the **Client**.
6.  **Client** decrypts the result using their secret key.

## ✨ Features

*   **Client-Server Architecture**: Built with Flask to simulate a real-world web scenario.
*   **BFV Encryption Scheme**: Utilizes the BFV scheme for secure integer arithmetic.
*   **Remote Computation**: The server calculates the sum of the encrypted vector without decryption.
*   **Data Integrity Verification**: The client locally computes the plaintext result to verify the accuracy of the homomorphic computation.
*   **User Interface**: A simple web interface to input data and visualize the encryption/decryption process.

## 🛠️ Technology Stack

*   **Language**: Python 3.x
*   **Web Framework**: Flask
*   **Encryption Library**: TenSEAL (Microsoft SEAL)
*   **HTTP Requests**: `requests`
*   **Utilities**: `numpy`

## 🚀 Getting Started

### Prerequisites

Ensure you have Python installed (Python 3.7+ is recommended for TenSEAL).

### Installation

1.  **Clone the repository** (or extract the project folder).
2.  **Install the required Python packages**:

    ```bash
    pip install flask tenseal requests numpy
    ```

### 🏃‍♂️ Running the Application

This system consists of two separate Flask applications: a Server and a Client. You need to run them in separate terminal windows.

#### Step 1: Start the Server
The server listens for encryption contexts and computation requests.

```bash
python server.py
# Running on http://127.0.0.1:5001
```

#### Step 2: Start the Client
The client hosts the web interface and handles key generation/encryption.

```bash
python client.py
# Running on http://127.0.0.1:5000
```

#### Step 3: Use the Application

1.  Open your web browser and navigate to `http://localhost:5000`.
2.  Click the **"Initialize Encryption"** button.
    *   This generates keys and registers the context with the server.
3.  Enter a list of numbers separated by commas (e.g., `10, 20, 30, 40`).
4.  Select an operation (Sum or Average).
5.  Click **"Process Data"**.
6.  View the results:
    *   **Encrypted Result**: The raw serialized data returned by the server.
    *   **Decrypted Result**: The final answer decrypted by your client.
    *   **True Result**: The locally calculated answer for verification.

## 📂 Project Structure

```
├── client.py           # Client-side Flask app (User Interface, Key Gen, Encryption)
├── server.py           # Server-side Flask app (Computation on Encrypted Data)
├── he_utils.py         # Helper methods for Serialization/Deserialization
├── templates/
│   └── client_index.html # Frontend HTML interface
└── README.md           # Project Documentation
```

## ⚠️ Important Notes

*   **Performance**: Homomorphic operations are computationally intensive. Large vectors or complex operations may take time.
*   **Data Types**: The BFV scheme operates on integers. For this demo, input numbers are treated as integers. The "Average" operation performs the division on the client side after decrypting the sum, as BFV does not support floating-point division directly.
*   **Security**: This is a demonstration. In a production environment, ensure secure channels (HTTPS) are used to transport the serialized encrypted data.

## 👥 Contributors

*   i221700
*   i221570
*   i221575
