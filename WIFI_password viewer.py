import subprocess

from pyparsing import line
profiles=subprocess.check_output("netsh wlan show profiles", shell=True).decode("utf-8").split("\n")
names=[line.split(":")[1].strip() for line in profiles if "Profile" in line]
for i,e in enumerate(names):
    results=subprocess.check_output(f"netsh wlan show profile {e} key=clear", shell=True).decode("utf-8").split("\n")
    results=[line.split(":")[1].strip() for line in results if "Key Content" in line]
    try:
        print(f"{i+1}. {e} : {results[0]}")
    except IndexError:
        print(f"{i+1}. {e} : No password set")  
        
        