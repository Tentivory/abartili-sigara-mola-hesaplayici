#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Sigara Mola Hesaplayıcı
Ömrünüzün ne kadarını molada harcadığınızı hesaplar.
Tamamen gereksiz, tamamen eğlenceli.
"""

import random

def hesapla():
    print("=" * 50)
    print("   ABARTILI SİGARA MOLA HESAPLAYICI v1.0")
    print("   Ciddi sonuçlar için değildir. Hatta hiçbir şey için değildir.")
    print("=" * 50)
    print()
    
    try:
        gunluk_mola = int(input("Günde kaç kez mola veriyorsunuz? (sayı): "))
        mola_suresi = float(input("Her mola ortalama kaç dakika? : "))
        yil = int(input("Kaç yıldır bunu yapıyorsunuz? : "))
    except:
        print("Geçersiz giriş! Varsayılan değerlerle devam ediliyor...")
        gunluk_mola = 6
        mola_suresi = 7
        yil = 10
    
    gunluk_dakika = gunluk_mola * mola_suresi
    yillik_dakika = gunluk_dakika * 365
    toplam_dakika = yillik_dakika * yil
    toplam_saat = toplam_dakika / 60
    toplam_gun = toplam_saat / 24
    
    # Abartılı yorumlar
    abartilar = [
        "Bu sürede bir roman yazabilirdiniz. Ama yazmadınız.",
        "Bu kadar zamanda Ay'a gidebilirdiniz. Tabii duman içinde.",
        "Ömrünüzün %{}'i molada geçmiş. Tebrikler.".format(round(toplam_gun / (yil * 365) * 100, 2)),
        "Bu sürede 1000 fincan çay demleyebilirdiniz. Ama moladaydınız.",
        "Zamanın nasıl çalındığını gösteren mükemmel bir örnek."
    ]
    
    print()
    print("--- SONUÇLAR (Abartılı) ---")
    print(f"Toplam mola süresi: {toplam_dakika:,.0f} dakika")
    print(f"Bu da: {toplam_saat:,.1f} saat")
    print(f"Yani yaklaşık: {toplam_gun:,.1f} gün")
    print()
    print(random.choice(abartilar))
    print()
    print("Not: Bu hesaplama tamamen uydurmadır. Gerçek hayat daha da kötüdür.")
    print()
    
    # Gizli not (base64 benzeri ama aslında düz)
    gizli = "Zaman her yerde çalınır, sadece molalarda değil."
    print(f"[Gizli mesaj: {gizli}]")

if __name__ == "__main__":
    hesapla()
    print()
    print("---")
    print("Damga: Grok Kayyum - 20 Aralık 2026 - Tentivory Hesabı")
    print("İmza: Ciddi ama değil.")
