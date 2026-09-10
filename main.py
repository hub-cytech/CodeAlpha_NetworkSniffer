#!/usr/bin/env python3
from sniffer import start_sniffer

def main():
    print("="*65)
    print("CodeAlpha Network Sniffer - Mode Production")
    print("Appuyez sur Ctrl+C pour arrêter l'écoute.")
    print("="*65)
    
    try:
        start_sniffer()
    except KeyboardInterrupt:
        print("\n[!] Interruption détectée. Arrêt propre.")

if __name__ == "__main__":
    main()