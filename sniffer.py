from scapy.all import sniff
from packet_analyzer import analyze_packet
import config

def start_sniffer():
    # Capture continue (store=False) sur l'interface définie dans config.py
    sniff(iface=config.INTERFACE, prn=analyze_packet, store=False)