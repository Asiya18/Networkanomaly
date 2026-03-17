from scapy.all import sniff
import pandas as pd

data = []

def process_packet(packet):
    if packet.haslayer("IP"):
        ip_layer = packet["IP"]
        data.append({
            "src": ip_layer.src,
            "dst": ip_layer.dst,
            "len": len(packet)
        })

def start_sniffing():
    sniff(prn=process_packet, count=50)
    return pd.DataFrame(data)