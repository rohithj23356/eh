def analyze_events(events):
    findings = []
    for event in events:
        kind = event.get("type")
        if kind == "duplicate_ssid":
            continue
        if kind == "deauth_count" and event.get("count", 0) > 100 and event.get("window_seconds", 0) <= 10:
            findings.append({
                "title": "Possible deauthentication burst",
                "description": f'{event["count"]} synthetic deauthentication events in {event["window_seconds"]} seconds.',
                "severity": "High", "score": 90
            })
        elif kind == "traffic_rate" and event.get("packets_per_second", 0) > max(500, event.get("baseline", 0) * 5):
            findings.append({
                "title": "Unusual traffic volume",
                "description": f'{event["packets_per_second"]} packets/sec versus baseline {event["baseline"]}.',
                "severity": "Medium", "score": 65
            })
        elif kind == "new_device" and not event.get("approved", True):
            findings.append({
                "title": "Unrecognized device",
                "description": f'Unapproved device detected: {event["mac"]}.',
                "severity": "High", "score": 85
            })
        elif kind == "wifi_security" and event.get("security") == "Open":
            findings.append({
                "title": "Open wireless security",
                "description": f'{event["ssid"]} is configured without wireless encryption in this simulation.',
                "severity": "High", "score": 88
            })
    # Correlate duplicate SSID entries using BSSID and security differences.
    aps = [e for e in events if e.get("type") == "duplicate_ssid"]
    groups = {}
    for ap in aps:
        groups.setdefault(ap.get("ssid"), []).append(ap)
    for ssid, group in groups.items():
        if len({x.get("bssid") for x in group}) > 1:
            mismatch = len({x.get("security") for x in group}) > 1
            findings.append({
                "title": "Possible rogue / duplicate access point",
                "description": f'{len(group)} access points advertise "{ssid}" with different BSSIDs'
                               + (" and different security settings." if mismatch else "."),
                "severity": "High" if mismatch else "Medium",
                "score": 92 if mismatch else 70
            })
    return findings
