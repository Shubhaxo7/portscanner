import socket
import datetime

# -------- Banner --------
print("=" * 50)
print("        Simple Python Network Scanner")
print("=" * 50)

# -------- Target Input --------
target = input("Enter Target IP or Domain: ")

# Convert domain to IP
try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Invalid Hostname!")
    exit()

print(f"\nScanning Target: {target_ip}")
print("Scan started at:", datetime.datetime.now())
print("-" * 50)

# -------- Port Range --------
start_port = int(input("Enter Start Port: "))
end_port = int(input("Enter End Port: "))

# -------- Scanning --------
for port in range(start_port, end_port + 1):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)  # Faster scanning
        
        result = sock.connect_ex((target_ip, port))
        
        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "Unknown Service"
            
            print(f"[OPEN] Port {port} - {service}")
        
        sock.close()
        
    except KeyboardInterrupt:
        print("\nScan stopped by user.")
        exit()
    except socket.error:
        print("Server not responding.")
        exit()

print("-" * 50)
print("Scan completed at:", datetime.datetime.now())