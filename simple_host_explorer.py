import subprocess
import threading
import sys

def discover_host(check, switch, net_id, host_id):
    ip_addr = f"192.168.{net_id}.{host_id}"
    ping_response = subprocess.run(["ping", switch, '2', ip_addr], capture_output=True, text=True)

    if check in ping_response.stdout:
        print(ip_addr)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("USAGE: python/python3 host_discovery.py <DEVICE_IP>")
    else:
        param = "-n" if sys.platform == "win32" else "-c"
        ttl = "TTL" if sys.platform == "win32" else "ttl"
        network = sys.argv[1].split('.')[2]

        for i in range(1, 255):
            new_thread = threading.Thread(target=discover_host, args=[ttl, param, network, i])
            new_thread.start()
