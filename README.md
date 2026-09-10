# 🛡️ CodeAlpha - Network Sniffer

Un analyseur de trafic réseau modulaire, robuste et sécurisé développé en **Python 3** avec **Scapy**.

Ce projet intercepte et décode le trafic réseau en temps réel à travers les différentes couches du modèle OSI : **Couche 2 (Ethernet/MAC)**, **Couche 3 (IP)**, **Couche 4 (Transport: TCP, UDP, ICMP)** et **Couche 7 (Payloads Applicatifs)**.

---

## 🌟 Fonctionnalités Principales

- **Décodage Multi-Couches OSI** :
  - **Couche 2 (Liaison)** : Extraction des adresses MAC source et destination (support des trames `Ethernet` natives.
  - **Couche 3 (Réseau)** : Extraction des adresses IP source et destination.
  - **Couche 4 (Transport)** : Identification du protocole (TCP, UDP, ICMP) et extraction des ports source/destination.
  - **Couche 7 (Application)** : Extraction et affichage sécurisé du payload des paquets (`Raw`).
- **Nettoyage Sécurisé de l'Affichage (Payload Sanitization)** :
  - Filtrage des caractères de contrôle ANSI et des octets non imprimables pour éviter la déformation de la console lors de la capture de trafic chiffré (HTTPS/TLS).
- **Arrêt Propre (Graceful Exit)** :
  - Interception des interruptions clavier (`Ctrl+C`) pour quitter le programme proprement sans traceback.
- **Suite de Tests Automatisés** :
  - Tests unitaires automatisés simulant des paquets ICMP et Ethernet/TCP sans impacter le réseau réel.

---

## 🏗️ Architecture du Projet

```text
CodeAlpha_NetworkSniffer/
│
├── main.py              # Point d'entrée principal & gestion des interruptions
├── sniffer.py           # Moteur de capture réseau (Scapy sniff)
├── packet_analyzer.py   # Logique d'analyse, décodage multi-couches et assainissement
├── config.py            # Configuration globale (Interface réseau, limites d'affichage)
├── requirements.txt     # Dépendances du projet (scapy==2.7.0)
│
├── tests/
│   └── tests_sniffer.py # Tests unitaires automatisés avec paquets forgés
│
├── .gitignore           # Exclusion des venv, caches __pycache__ et logs
└── README.md            # Documentation du projet
```

---

## 🚀 Installation & Configuration

### Préréquis

- **Python 3.9+**
- Droits administrateur (`sudo` / `root`) requis pour la capture de sockets bruts (*raw sockets*).

### 1. Cloner le dépôt

```bash
git clone https://github.com/hub-cytech/CodeAlpha_NetworkSniffer.git
cd CodeAlpha_NetworkSniffer
```

### 2. Créer et activer un environnement virtuel

**Sur macOS / Linux / Kali :**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## 💻 Utilisation

### Lancement du Sniffer

Exécutez le script principal avec les privilèges d'administrateur (`sudo`) :

```bash
sudo ./venv/bin/python main.py
```

### Exemple de Sortie Console

```text
=================================================================
CodeAlpha Network Sniffer - Mode Production
Appuyez sur Ctrl+C pour arrêter l'écoute.
=================================================================
[*] [ICMP] IP: 192.168.1.10 ---> 8.8.8.8 | MAC: a4:83:e7:12:34:56 -> 00:11:22:33:44:55 | Ping Request/Reply
[*] [TCP] IP: 192.168.1.10 ---> 95.100.133.227 | MAC: a4:83:e7:12:34:56 -> 00:11:22:33:44:55 | Ports: 64963 -> 443
      [>] Payload: ................Hi...-,X].K!P[`-0l'3gXsoa4wF,j2Ny^.Dh)...
```

---

## 🧪 Tests Unitaires

Pour exécuter la suite de tests unitaires sans besoin de privilèges `sudo` ni d'impact sur votre réseau :

```bash
python3 -m unittest discover tests/
```

**Résultat attendu :**

```text
..
----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
```

---

## ⚙️ Personnalisation (`config.py`)

Vous pouvez ajuster les paramètres globaux dans `config.py` :

```python
# Interface réseau spécifique (ex: "eth0", "wlan0", "en0"). None = écoute sur toutes les interfaces
INTERFACE = None

# Nombre maximum de caractères du payload affichés par paquet
MAX_PAYLOAD_DISPLAY = 120
```

---

## 🔒 Sécurité & Avertissement

> [!IMPORTANT]
> Ce projet est développé dans un cadre éducatif et de stage (**CodeAlpha**). L'interception de paquets réseau ne doit être effectuée que sur des réseaux autorisés ou à des fins de test locales. L'auteur n'est pas responsable d'une utilisation malveillante.
