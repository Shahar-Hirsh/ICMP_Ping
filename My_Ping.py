from scapy.all import *
import sys


req = sys.argv
ip = req[1]
times = req[-1]

request_packet = IP(dst=ip)/ICMP(id = (1,times),type="echo-request")

ans, unans = sr(request_packet , timeout = 1, verbose=0)


print(f"Sending {len(ans)+len(unans)} packets to {ip} Received {len(ans)} reply packets.")
