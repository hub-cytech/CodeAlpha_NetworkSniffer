from scapy.layers.l2 import Ether
from scapy.layers.inet import IP, TCP, UDP, ICMP
from scapy.packet import Raw
from config import MAX_PAYLOAD_DISPLAY


def sanitize_text(text):
    # Remplace tous les caractères non-imprimables et de contrôle par un point '.'
    return "".join(c if (c.isprintable() and c not in ['\n', '\r', '\t', '\x0b', '\x0c']) else '.' for c in text)

def analyze_packet(packet):
    # Ignore le trafic non-IP
    if not packet.haslayer(IP):
        return

    # Couche 2 (Liaison - Ethernet MAC)
    mac_info = ""
    if packet.haslayer(Ether):
        mac_info = f" | MAC: {packet[Ether].src} -> {packet[Ether].dst}"

    # Couche 3 (Réseau - IP)
    ip_src = packet[IP].src
    ip_dst = packet[IP].dst
    protocol = "UNKNOWN"
    port_info = ""
    payload_data = ""

    # Couche 4 (Transport - TCP/UDP/ICMP)
    if packet.haslayer(TCP):
        protocol = "TCP"
        port_info = f" | Ports: {packet[TCP].sport} -> {packet[TCP].dport}"
    elif packet.haslayer(UDP):
        protocol = "UDP"
        port_info = f" | Ports: {packet[UDP].sport} -> {packet[UDP].dport}"
    elif packet.haslayer(ICMP):
        protocol = "ICMP"
        port_info = " | Ping Request/Reply"

    # Couche 7 (Application - Payload)
    if packet.haslayer(Raw):
        raw_bytes = packet[Raw].load
        decoded_text = raw_bytes.decode('utf-8', errors='ignore')
        clean_text = sanitize_text(decoded_text)
        if clean_text.strip():
            payload_data = f"\n      [>] Payload: {clean_text[:MAX_PAYLOAD_DISPLAY]}..."

    print(f"[*] [{protocol}] IP: {ip_src} ---> {ip_dst}{mac_info}{port_info}{payload_data}")