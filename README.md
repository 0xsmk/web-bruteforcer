
#  Web Login Bruteforcer

A simple Python tool for brute-forcing web login forms using wordlists.

##  Features
- Brute-force login forms with username and password lists
- Supports custom username/password field names
- Detects failed logins using a response string (default: `Invalid`)
- Saves valid credentials to a file

##  Requirements
- Python 3
- `requests` library

Install dependencies:
```bash
pip install requests
````

##  Usage

Run the script with:

```bash
python bruteforce.py --url http://example.com/login \
    --userlist users.txt \
    --passlist rockyou.txt \
    --fail-string "Incorrect password" \
    --userfield username \
    --passfield password
```

##  Example

```bash
python bruteforce.py --url http://testphp.vulnweb.com/login.php \
    --userlist users.txt \
    --passlist passwords.txt
```

Output:

```
[-] Failed: admin:1234
[+] Valid credentials found: admin:test
```

## ⚠️ Disclaimer

This project is created for **educational purposes only**.
Do not use it on systems without permission.

