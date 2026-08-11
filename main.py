import random
import time
import os

# ANSI түс кодтары (Экранды жасыл ғып бояу үшін)
GREEN = "\033[92m"
BRIGHT_GREEN = "\033[1;92m"
RESET = "\033[0m"

# Экранды тазалау
os.system('clear')

# Рандом символдар жинағы
CHARS = "0123456789ABCDEFabcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()_+-=[]{}|;:,.<>?"

# Өтірік хакерлік статустар
LOGS = [
    "[+] Connecting to proxy server 192.168.1.104...",
    "[+] Bypassing firewall security protocols...",
    "[!] Decrypting SSL key: 0x89F4A2B99...",
    "[+] Accessing main database tables...",
    "[!] Injecting SQL payload into root partition...",
    "[+] Extracting user credentials...",
    "[!] System override complete. Root access granted!"
]

print(BRIGHT_GREEN + "=== HACKING SIMULATION INITIALIZED ===" + RESET)
time.sleep(1)

try:
    while True:
        # 8% ықтималдықпен «хакерлік» лог шығады, қалған уақытта рандом символдар
        if random.random() < 0.08:
            log = random.choice(LOGS)
            print(BRIGHT_GREEN + log + RESET)
            time.sleep(0.15)
        else:
            # Экран еніне сәйкес рандом ұзындықтағы жасыл сөздер
            length = random.randint(30, 70)
            line = "".join(random.choice(CHARS) for _ in range(length))
            print(GREEN + line + RESET)
            time.sleep(0.02)  # Скоростты реттеу (азайтсаңыз жылдамдайды)

except KeyboardInterrupt:
    print("\n" + BRIGHT_GREEN + "[!] Simulation stopped by user." + RESET)
  
