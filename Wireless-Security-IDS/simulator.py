from datetime import datetime
from detector import analyze_events

STATE = {"devices": [], "alerts": [], "events": [], "scans": 0}

def now():
    return datetime.now().strftime("%H:%M:%S")

def reset_state():
    STATE.update({"devices": [], "alerts": [], "events": [], "scans": 0})

def _event(kind, message, severity="info"):
    return {"time": now(), "type": kind, "message": message, "severity": severity}

def run_scenario(scenario):
    scenarios = {
        "evil_twin": {
            "name": "Evil Twin / Rogue AP",
            "devices": [
                {"name":"College_WiFi", "mac":"AA:BB:CC:11:22:33", "ip":"192.168.1.1", "kind":"Access point", "status":"Trusted"},
                {"name":"College_WiFi", "mac":"DD:EE:FF:44:55:66", "ip":"192.168.1.9", "kind":"Access point", "status":"Simulated"}
            ],
            "events": [
                {"type":"duplicate_ssid","ssid":"College_WiFi","bssid":"AA:BB:CC:11:22:33","security":"WPA2"},
                {"type":"duplicate_ssid","ssid":"College_WiFi","bssid":"DD:EE:FF:44:55:66","security":"Open"}
            ]
        },
        "deauth": {
            "name": "Deauthentication Burst",
            "devices": [{"name":"Test AP","mac":"10:20:30:40:50:60","ip":"192.168.1.1","kind":"Access point","status":"Trusted"}],
            "events": [{"type":"deauth_count","count":185,"window_seconds":10}]
        },
        "traffic": {
            "name": "Suspicious Traffic Pattern",
            "devices": [{"name":"Lab-Laptop","mac":"22:33:44:55:66:77","ip":"192.168.1.24","kind":"Client","status":"Monitored"}],
            "events": [{"type":"traffic_rate","packets_per_second":2400,"baseline":180}]
        },
        "unknown_device": {
            "name": "Unknown Device Joined",
            "devices": [{"name":"Unknown-Client","mac":"9A:8B:7C:6D:5E:4F","ip":"192.168.1.77","kind":"Client","status":"Unknown"}],
            "events": [{"type":"new_device","mac":"9A:8B:7C:6D:5E:4F","approved":False}]
        },
        "weak_security": {
            "name": "Weak Wi-Fi Configuration",
            "devices": [{"name":"Guest_Network","mac":"12:34:56:78:90:AB","ip":"192.168.1.1","kind":"Access point","status":"Needs review"}],
            "events": [{"type":"wifi_security","ssid":"Guest_Network","security":"Open"}]
        }
    }
    if scenario not in scenarios:
        raise ValueError("Unknown simulation scenario.")
    sample = scenarios[scenario]
    findings = analyze_events(sample["events"])
    STATE["scans"] += 1
    STATE["devices"] = sample["devices"]
    STATE["alerts"] = findings
    STATE["events"] = [_event(sample["name"], "Synthetic scenario executed", "info")]
    for finding in findings:
        STATE["events"].append(_event(finding["title"], finding["description"], finding["severity"].lower()))
    return {"scenario": sample["name"], "findings": findings}

def get_state():
    return STATE
