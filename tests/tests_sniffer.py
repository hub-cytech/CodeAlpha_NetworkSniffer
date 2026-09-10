import unittest
from scapy.layers.l2 import Ether
from scapy.layers.inet import IP, ICMP, TCP
from packet_analyzer import analyze_packet

class TestPacketAnalyzer(unittest.TestCase):
    def test_analyse_ping(self):
        # 1. Forge d'un faux paquet IP/ICMP
        faux_paquet = IP(src="192.168.1.10", dst="8.8.8.8")/ICMP()
        try:
            analyze_packet(faux_paquet)
            succes = True
        except Exception as e:
            succes = False
        self.assertTrue(succes)

    def test_analyse_ethernet_tcp(self):
        # 2. Forge d'un faux paquet Ethernet/IP/TCP avec adresses MAC
        faux_paquet_ether = Ether(src="aa:bb:cc:dd:ee:ff", dst="11:22:33:44:55:66")/IP(src="192.168.1.10", dst="8.8.8.8")/TCP(sport=12345, dport=80)
        try:
            analyze_packet(faux_paquet_ether)
            succes = True
        except Exception as e:
            succes = False
        self.assertTrue(succes)

if __name__ == '__main__':
    unittest.main()