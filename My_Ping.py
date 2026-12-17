from scapy.all import *

identifier = (2,3)
request_packet = IP(dst="www.google.com")/ICMP(id = identifier,type="echo-request")

ans, unans = sr(request_packet , timeout = 1, verbose=0)


if ans:
    for num in range(len(ans)):
        if ans[num][1][ICMP].id == identifier[num]:
            print(f"the response's id was the same - {ans[num][1][ICMP].id}")
        else:
            print(f"the response's id was different - {ans[num][1][ICMP].id}")
else:
    print("no response")
