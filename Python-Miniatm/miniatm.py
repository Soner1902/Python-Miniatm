bakiye = 28075
sifre = 12345


def para_cekme(miktar):
    
    global bakiye
    bakiye -= miktar
    print(f"Yeni  Miktar: {bakiye} TL")

def bakiye_sorgulama():
    print(f"Bakiyeniz: {bakiye} TL")

def para_yatirma(miktar):
    
    global bakiye
    bakiye += miktar
    print(f"Yeni bakiyeniz: {bakiye} TL")
    
girilen_sifre = int(input("Lütfen şifrenizi giriniz: "))
if girilen_sifre == sifre:
    print("Şifre doğru. ATM işlemlerine devam edebilirsiniz.")
    while True :
            secim = input("""ATM'ye Hoşgeldiniz
                1.Bakiye Sorgulama
                2.Para Yatırma
                3.Para Çekme
                4.Çıkış""")
        
            if secim == "1":
                bakiye_sorgulama()           

            elif secim == "2":
                b = int(input("Lütfen yatırmak istediğiniz miktarı giriniz: ")) 
                para_yatirma(b) 
        # 0 parametresi ile fonksiyon çağrılıyor
            elif secim ==  "3":
                a = int(input("Çekmek istediğiniz miktarı giriniz: "))
                para_cekme(a)

            elif secim == "4":
                print("Bizi tercih  ettiğiniz  için teşekkür ederiz bb")
                break
else:   
    print("Şifre yanlış. Lütfen tekrar deneyin.")

    

