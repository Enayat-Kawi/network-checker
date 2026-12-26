import subprocess 
from datetime import datetime
addresses = ['127.0.0.1', '192.0.2.1']
for address in addresses:   
    result =subprocess.run(['ping', '-n', '1', address], capture_output=True)
    if b'TTL=' in result.stdout:
        status = 'online'
    else:
        status = 'offline'
    line = f'{datetime.now()}: {address} -> {status}'
    print(line)
    with open('log.txt', 'a') as f:
        f.write(line + '\n')