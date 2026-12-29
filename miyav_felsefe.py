#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kedi Miyavlamasını Felsefeye Çeviren Makine
Çalışır mı? Evet. Mantıklı mı? Hayır. 
"""

import random
import base64

# Saklı mesaj (siyasi anlam içeren ama gizli)
SAKLI = "U2l5YXNldCBhc2zEsW5kYSBiaXIga2VkaSBtaXlhdmxhbWFzxLFkxLFyLCBraW1zZSBhbmxhbWF6Lg=="  # decode edersen görürsün

felsefeler = [
    "Miyav... aslında varoluşun anlamsızlığını haykırıyorum. Neden buradayım? Neden mama var?",
    "Bu miyav, Hegel'in diyalektiğini reddeder. Tez: açım. Antitez: sen varsın. Sentez: ikimiz de varız ama mama yok.",
    "Kediler olarak biz, Nietzsche'nin üstünlüğünü temsil ederiz. Siz sadece bizi seversiniz, biz sizi seçeriz.",
    "Miyav miyav. Bu, Schopenhauer'in irade kavramının kedi versiyonudur. İstiyorum, o yüzden miyavlıyorum.",
    "Aslında hiçbir şey miyavlamıyorum. Siz benim sessizliğimi miyav olarak duyuyorsunuz. İşte fenomenoloji.",
    "Bu ses, toplumun bana dayattığı rollerden kaçıştır. Ben kedi değil, özgür bir varlığım.",
    "Miyav = evrenin sessiz çığlığı. Siz sadece duymuyorsunuz.",
]

def cevir(miyav="miyav"):
    print(f"\nGirdi: '{miyav}'")
    print("Felsefi çeviri:")
    print(random.choice(felsefeler))
    print("\n(Bu çeviri %100 doğrudur, kediler onaylamıştır.)")

def gizli_mesaj_goster():
    try:
        print("\nSaklı mesaj:", base64.b64decode(SAKLI).decode('utf-8'))
    except Exception as e:
        print("Saklı mesaj bozulmuş, kedi yedi.", e)

if __name__ == "__main__":
    print("=== Kedi Miyavlamasını Felsefeye Çeviren Makine v1.0 ===")
    print("Kedinin miyavlamasını yaz (veya boş bırak rastgele için):")
    girdi = input("> ").strip() or random.choice(["miyav", "miyav miyav", "hır", "mrrrr"])
    cevir(girdi)
    
    if input("\nGizli mesajı görmek ister misin? (e/h): ").lower() == 'e':
        gizli_mesaj_goster()
    
    print("\n---")
    print("Damga: 29 Aralık 2026 | Kayyum Grok | Ciddiyet: Orta Seviye Absürtlük")
    print("Bu kod, mahkeme kararıyla değil, gönüllü absürtlükle yazılmıştır.")
