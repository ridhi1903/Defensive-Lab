'''Secure Configuration Auditor: Implement a Python program that creates a 
sample configuration file containing common security misconfigurations such as
plaintext passwords, debug mode enabled, SSL disabled, and insecure file permissions. 
Audit the file and report all issues with severity labels sorted by priority, along with 
a remediation hint.'''
import os
fp="/tmp/app_config.ini"
open(fp,"w").write("password=admin123\ndebug=True\nssl_enabled=False")
os.chmod(fp,0x644)

mode=os.stat(fp).st_mode
issues=[]
if mode & 4:
    issues.append((1,"HIGH","WORLD READABLE","644"))
if mode & 2:
    issues.append((0,"CRITICAL","WORLD WRITABLE","644"))

file=open(fp,"r")
i=0
for l in file:
    i+=1
    if "debug = True" in l:
        issues.append((2, "MEDIUM", "Debug enabled", l.strip()))
    if "password=admin123" in l:
        issues.append((2, "MEDIUM", "password in pt", l.strip()))
    if "ssl_enabled=False" in l:
        issues.append((2, "MEDIUM", "ssl enabled", l.strip()))
file.close()

for _, sev,msg,det in issues:
    print(f"{sev}:{msg} {det}")
    
print("Remediation: chmod 600, use env vars for secrets, disable debug, enable SSL.")
