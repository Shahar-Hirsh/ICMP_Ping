import warnings
warnings.filterwarnings("ignore") #ignore warning about scapy in cmd

from scapy.all import *
import sys



req = sys.argv
if not len(req) == 3:
    print("the request should only have 3 parts!!!! - file_Name Ip positive_number ")
elif not req[-1].isdigit() or int(req[-1]) ==  0:
    print("you have to enter a positive number!!!!!!!!!")
else:
    ip = req[1]
    times = int(req[-1])

    request_packet = IP(dst=ip)/ICMP(id = (1,times),type="echo-request")

    ans, unans = sr(request_packet , timeout = 1, verbose=0)

    print(f"Sending {len(ans)+len(unans)} packets to {ip} Received {len(ans)} reply packets.")
