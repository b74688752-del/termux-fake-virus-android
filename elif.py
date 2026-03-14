import os
import time

def sahte_kapanis():
    print("\033[91m[KRITIK HATA] Çekirdek Panigı (Kernel Panic) Tespit Edildi!\033[0m")
    time.sleep(2)
    print("Bellek dökümü alınıyor: 0x00045AF...")
    time.sleep(1.5)
    print("Cihazın donanım sağlığı için sistem kapatılıyor.")
    
    # Geri sayım
    for i in range(5, 0, -1):
        print(f"Kapanmaya kalan: {i}")
        time.sleep(1)
    
    # Ekranı temizleyip simsiyah bırakır
    os.system('clear') 
    print("\n" * 100) # Ekranı aşağı kaydırarak boş bırakır
    print("SISTEM KAPALI")

if __name__ == "__main__":
    sahte_kapanis()