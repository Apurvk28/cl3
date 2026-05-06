from xmlrpc.server import SimpleXMLRPCServer
import math

# Function to calculate factorial
def factorial(n):
    if n < 0:
        return "Factorial not possible for negative numbers"
    return math.factorial(n)

# Create server
server = SimpleXMLRPCServer(("localhost", 8000))

print("RPC Server Running on Port 8000...")

# Register function
server.register_function(factorial, "factorial")

# Start server
server.serve_forever()