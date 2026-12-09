import subprocess

def get_wifi_passwords():
    # Capture the list of all saved Wi-Fi profiles
    data = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles']).decode('utf-8', errors="backslashreplace").split('\n')
    
    # Extract profile names
    profiles = [i.split(":")[1][1:-1] for i in data if "All User Profile" in i]
    
    print(f"{'Wi-Fi Name':<30} | {'Password'}")
    print("-" * 45)

    for name in profiles:
        try:
            # Capture the details for each specific profile
            results = subprocess.check_output(['netsh', 'wlan', 'show', 'profile', name, 'key=clear']).decode('utf-8', errors="backslashreplace").split('\n')
            
            # Extract the password (Key Content)
            passwords = [b.split(":")[1][1:-1] for b in results if "Key Content" in b]
            
            try:
                print(f"{name:<30} | {passwords[0]}")
            except IndexError:
                print(f"{name:<30} | [No Password Found/Open Network]")
        except subprocess.CalledProcessError:
            print(f"{name:<30} | [Error fetching data]")

if __name__ == "__main__":
    get_wifi_passwords()