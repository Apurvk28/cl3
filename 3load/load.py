import random

# -----------------------------------
# SERVERS
# -----------------------------------

servers = {
    "Server-1": 0,
    "Server-2": 0,
    "Server-3": 0
}

# -----------------------------------
# CLIENT REQUESTS
# -----------------------------------

requests = [f"Request-{i}" for i in range(1, 11)]

print("Incoming Client Requests:")
print(requests)

# ===================================
# ROUND ROBIN LOAD BALANCING
# ===================================

print("\n===== ROUND ROBIN LOAD BALANCING =====")

server_names = list(servers.keys())

for i, request in enumerate(requests):

    # Select server using round robin
    selected_server = server_names[i % len(server_names)]

    print(f"{request} assigned to {selected_server}")

# ===================================
# LEAST CONNECTION LOAD BALANCING
# ===================================

print("\n===== LEAST CONNECTION LOAD BALANCING =====")

# Reset server loads
for server in servers:
    servers[server] = 0

for request in requests:

    # Select server with minimum load
    selected_server = min(servers, key=servers.get)

    # Assign request
    servers[selected_server] += 1

    print(f"{request} assigned to {selected_server}")

    print("Current Server Loads:", servers)

# ===================================
# RANDOM LOAD BALANCING
# ===================================

print("\n===== RANDOM LOAD BALANCING =====")

for request in requests:

    selected_server = random.choice(server_names)

    print(f"{request} assigned to {selected_server}")