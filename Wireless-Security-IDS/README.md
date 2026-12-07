# Wireless Network Security Assessment & Threat Detection

A local, synthetic Wi-Fi security simulation and detection dashboard. It does **not** scan nearby networks, transmit wireless frames, deauthenticate devices, or capture credentials.

## Requirements
- Python 3.9 or newer
- Windows, macOS, or Linux

## Run on Windows
1. Extract the ZIP.
2. Open the extracted `Wireless-Security-IDS` folder in VS Code.
3. Open Terminal in VS Code.
4. Create and activate a virtual environment (recommended):

```powershell
py -m venv .venv
.venv\Scripts\activate
```

5. Install dependencies:

```powershell
py -m pip install -r requirements.txt
```

6. Start the dashboard:

```powershell
py app.py
```

7. Open http://127.0.0.1:5000 in your browser.

## Run on macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

## Included scenarios
- Evil Twin / duplicate SSID (synthetic)
- Deauthentication burst (synthetic event counts only)
- Suspicious traffic volume (synthetic metrics)
- Unknown device joining (synthetic)
- Weak/open Wi-Fi configuration (synthetic)

## Important limitations
This starter project demonstrates detection logic using generated test data. It is not a production wireless IDS and does not prove that a real network is under attack. Duplicate SSIDs alone are not proof of an Evil Twin; investigate BSSID, security settings, signal behavior, and trusted router inventory. Use real-world monitoring only on networks you own or have explicit permission to assess.
