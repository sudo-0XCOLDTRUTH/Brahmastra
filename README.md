# Brahmastra

Automated Bug Bounty Recon Framework

Author: 0XCOLDTRUTH

## Features

- Subdomain discovery
- Alive host detection
- Endpoint discovery
- Parameter extraction
- XSS scanning
- SQL Injection scanning
- Directory brute force
- Subdomain takeover detection
- API discovery

## Run

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python3 brahmastra.py -d domains.txt
