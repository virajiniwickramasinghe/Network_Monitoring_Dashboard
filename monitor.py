import os
import time

# A list of different network targets to monitor
TARGETS = {
    "Google DNS": "8.8.8.8",
    "Cloudflare DNS": "1.1.1.1",
    "Local Gateway": "192.168.1.1", # This is usually your home router
    "Non-Existent IP": "10.99.99.99" # This should fail on purpose to test the offline status
}

print("--- Starting Advanced Multi-Device Network Monitor ---\n")

while True:
    print(f"--- Scan started at {time.strftime('%H:%M:%S')} ---")
    
    # Loop through each device in our dictionary
    for name, ip in TARGETS.items():
        # Ping the IP address
        response = os.system(f"ping -n 1 -w 500 {ip} > nul")
        
        if response == 0:
            print(f"  [{name} ({ip})]: ONLINE ✅")
        else:
            print(f"  [{name} ({ip})]: OFFLINE ❌")
            
    print("-" * 40)
    # Wait 10 seconds before scanning the whole network list again
    time.sleep(10)