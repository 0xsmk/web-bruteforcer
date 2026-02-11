#  Web Login Bruteforcer

Multi-threaded HTTP login bruteforcer with proxy support, smart success detection, and real-time progress tracking.

##  Current Features

- **Multi-threading** – fast parallel requests (`--threads`)
- **Smart success detection** – 302 redirects, fail-string, response length
- **Proxy rotation** – HTTP/HTTPS/SOCKS proxy support (`--proxy-list`)
- **Random User-Agent** – avoids basic fingerprinting
- **Progress bar** – real-time feedback with `tqdm`
- **Stop on first success** – saves time (`--stop-on-first`)
- **Output saving** – valid credentials saved to file

##  Planned Features

- **Basic Authentication** - bruteforce HTTP Basic Auth
- **Digest Authentication** – support for Digest Auth
- **JSON API support** – login via JSON instead of form-data
- **Session resume** – save and restore progress
- **CAPTCHA bypass** – 2captcha/rucaptcha integration
- **Response analysis** – automatic fail-string detection
- **Wordlist generator** – create custom wordlists by pattern
- **GUI version** – simple graphical interface

##  Requirements

- Python 3.6+
- `requests`
- `tqdm`

Install dependencies:

```bash
pip install requests tqdm
```

##  Usage

### Basic form bruteforce

```bash
python bruteforcer.py --url http://example.com/login \
    --userlist wordlists/users.txt \
    --passlist wordlists/passwords.txt \
    --userfield username \
    --passfield password \
    --fail-string "Invalid"
```

### With proxy rotation

```bash
python bruteforcer.py --url http://example.com/login \
    --userlist users.txt \
    --passlist passwords.txt \
    --proxy-list proxies.txt \
    --threads 20
```

`proxies.txt` format:

```
http://45.155.205.33:8080
socks5://185.162.231.43:1080
47.254.36.213:3128
```

### Stop on first valid credential

```bash
python bruteforcer.py --url http://example.com/login \
    --userlist users.txt \
    --passlist passwords.txt \
    --stop-on-first
```

##  Arguments

| Argument | Description |
|----------|-------------|
| `--url` | Target login URL |
| `--userlist` | File with usernames |
| `--passlist` | File with passwords |
| `--userfield` | Username field name (default: `username`) |
| `--passfield` | Password field name (default: `password`) |
| `--fail-string` | Text indicating failed login (default: `Invalid`) |
| `--outfile` | Output file for valid credentials (default: `valid.txt`) |
| `--threads` | Number of threads (default: `5`) |
| `--stop-on-first` | Stop after first successful login |
| `--proxy-list` | File with proxies (one per line) |
| `--proxy-type` | Proxy type: `http`, `socks4`, `socks5` (default: `http`) |

##  Example output

```
[*] Usernames: 3, Passwords: 4
[*] Total combinations: 12
[*] Threads: 5
[*] Loaded 25 proxies from proxies.txt
--------------------------------------------------
🔄 Bruteforcing: 100%|██████████████████| 12/12 [00:02<00:00, 5.62req/s]

[✅] SUCCESS! admin:secret [302 Redirect] [Proxy: http://45.155.205.33:8080]
--------------------------------------------------
[✅] Found credentials: 1
     admin:secret
```

##  Disclaimer

This tool is for **educational purposes only**.  
Unauthorized testing against systems you do not own is illegal.  
Use only on targets you have explicit permission to test.
