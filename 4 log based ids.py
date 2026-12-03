LOGS = [
    '2024-01-15 10:00:01 192.168.1.5 LOGIN FAILED user=admin',
    '2024-01-15 10:00:02 192.168.1.5 LOGIN FAILED user=admin',
    '2024-01-15 10:00:03 192.168.1.5 LOGIN FAILED user=admin',
    '2024-01-15 10:00:04 192.168.1.5 LOGIN FAILED user=root',
    '2024-01-15 10:00:05 192.168.1.5 LOGIN FAILED user=admin',
    '2024-01-15 10:01:00 10.0.0.2 LOGIN SUCCESS user=alice',
    '2024-01-15 10:02:00 192.168.1.7 PORT_SCAN detected=True ports=22,80,443',
    '2024-01-15 10:03:00 192.168.1.5 LOGIN FAILED user=root',
    '2024-01-15 10:04:00 10.0.0.3 LOGIN SUCCESS user=bob',
    '2024-01-15 10:05:00 192.168.1.100 LARGE_TRANSFER bytes=50000000'
]

fails = {}
for l in LOGS:
    _, _, ip, evt, tail = l.split(maxsplit=4)
    if 'FAILED' in tail:
        fails[ip] = fails.get(ip, 0) + 1
        if fails[ip] == 4: print(f"[HIGH][BRUTE FORCE] IP {ip} — 4 failed logins")
    elif evt == 'PORT_SCAN':
        print(f"[MEDIUM][PORT SCAN] IP {ip} — port scanning detected")
    elif evt == 'LARGE_TRANSFER' and (b := int(tail[6:])) > 1e7:
        print(f"[CRITICAL][DATA EXFIL] IP {ip} — {b/1e6:.1f} MB transferred")
