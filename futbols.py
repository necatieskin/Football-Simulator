import random
import time

Yildirimlar = {"Takim ismi": "Yildirimlar", "Hucum": 85 , "Savunma": 60}
Duvarlar = {"Takim ismi": "Duvarlar", "Hucum": 65, "Savunma": 80}
Dengeliler = {"Takim ismi": "Dengeliler", "Hucum": 75, "Savunma": 75}
Gencler = {"Takim ismi": "Gencler", "Hucum": 65, "Savunma": 70}

secilen_takim = input("Takiminizi secin: \n 1)Yildirimlar(Hücum: 85  Savunma: 60) \n 2)Duvarlar(Hucum: 65, Savunma: 80) \n 3)Dengeliler(Hucum: 75, Savunma: 75) \n 4)Gencler(Hucum: 65, Savunma: 70) \n seçiminiz:")

if(secilen_takim== "Yildirimlar" or secilen_takim=="1"):
      print("işte takımınız:" ,Yildirimlar)
      secilen_takim=Yildirimlar
elif(secilen_takim=="Duvarlar" or secilen_takim=="2"):
      print("işte takımınız:" ,Duvarlar)
      secilen_takim=Duvarlar
elif(secilen_takim=="Dengeliler" or secilen_takim=="3"):
      print("işte takımınız:" ,Dengeliler)
      secilen_takim=Dengeliler
elif(secilen_takim=="Gencler" or secilen_takim=="4"):
      print("işte takımınız:" ,Gencler)
      secilen_takim=Gencler
else:
      print("hatalı secim varsayılan olarak gencler secildi", Gencler)

turnuva_takımları=[Yildirimlar,Duvarlar,Dengeliler,Gencler]

random.shuffle(turnuva_takımları)
random.choice(turnuva_takımları)

turnuva_takımları.remove(secilen_takim)
turnuva_takımları.insert(0,secilen_takim)

print("----TURNUVA TAKIMLARI----")

for takim in turnuva_takımları:
      print(f"{takim["Takim ismi"]}")


yari_final_1=turnuva_takımları[0],turnuva_takımları[1]
yari_final_2=turnuva_takımları[2],turnuva_takımları[3]

print(f"1. YARI FİNAL: {yari_final_1[0]['Takim ismi']} vs {yari_final_1[1]['Takim ismi']}")
print(f"2. YARI FİNAL: {yari_final_2[0]['Takim ismi']} vs {yari_final_2[1]['Takim ismi']}")



print("lig baslıyor...")

print("------------------------------------------------------")

print(f"ilk maç:{yari_final_1[0]['Takim ismi']} vs {yari_final_1[1]['Takim ismi']}")
print("-----------------------------------------------------")

ev_sahibi, deplasman = 0,0

mac_skoru= print(f"{yari_final_1[0]['Takim ismi']}={ev_sahibi}-{deplasman}={yari_final_1[1]['Takim ismi']}")

for i in range(1):
      time.sleep(3)
      print("ev sahibi takımın atağı hızla geldiler")
      time.sleep(3)
      
      if(yari_final_1[0]['Hucum']+random.randint(1,30)>yari_final_1[1]['Savunma']+random.randint(1,30)):
            print("GOOOOLLL")
            time.sleep(1)
            ev_sahibi=ev_sahibi+1
            print(f"{yari_final_1[0]['Takim ismi']}={ev_sahibi}-{deplasman}={yari_final_1[1]['Takim ismi']}")
           


      else:print(" top savunma tarafından uzaklaştırıldı")

print("-----------------------------------------------------------")

for i in range(1):
      time.sleep(3)
      print("deplasman takımı kontra atakla çıktı")
      time.sleep(3)
      
      if(yari_final_1[1]['Hucum']+random.randint(1,30)>yari_final_1[0]['Savunma']+random.randint(1,30)):
            print("GOOOOLLL")
            time.sleep(1)
            
            deplasman=deplasman+1
            print(f"{yari_final_1[0]['Takim ismi']}={ev_sahibi}-{deplasman}={yari_final_1[1]['Takim ismi']}")
            

      else:print(" top savunma tarafından uzaklaştırıldı")

print("----------------------------------------------------")

for i in range(1):
      time.sleep(3)
      print("ev sahibi hızlı paslarla ileri çıktı")
      time.sleep(3)
      
      if(yari_final_1[0]['Hucum']+random.randint(1,30)>yari_final_1[1]['Savunma']+random.randint(1,30)):
            print("GOOOOLLL")
            time.sleep(1)
            ev_sahibi=ev_sahibi+1
            print(f"{yari_final_1[0]['Takim ismi']}={ev_sahibi}-{deplasman}={yari_final_1[1]['Takim ismi']}")
                    
  
            

      else:print(" top savunma tarafından uzaklaştırıldı")

print("---------------------------------------------------")


for i in range(1):
      time.sleep(3)
      print("deplasman takımı ceza sahasına girdi")
      time.sleep(3)
      
      if(yari_final_1[1]['Hucum']+random.randint(1,30)>yari_final_1[0]['Savunma']+random.randint(1,30)):
            print("GOOOOLLL")
            time.sleep(1)
            
            deplasman=deplasman+1
            print(f"{yari_final_1[0]['Takim ismi']}={ev_sahibi}-{deplasman}={yari_final_1[1]['Takim ismi']}")
            

      else:print(" top savunma tarafından uzaklaştırıldı")

print("--------------------------------------------------")

ev_hucum_puanı=0
ev_savunma_puanı=0
dep_hucum_puanı=0
dep_savunma_puanı=0

print("--------------------------------------------------")


print("TAKTİK ZAMANI ")
print("1-) Tüm Hatlarla Saldır")
print("2-) Otobüsü Kaleye Çek")
print("3-) Dengeli Devam Et")

taktik=input("seçiminiz:")

if(taktik=="1"):
      ev_hucum_puanı=ev_hucum_puanı+15
      ev_savunma_puanı=ev_savunma_puanı-10
      print("değişiklikleriniz takıma yansıtıldı.")

elif(taktik=="2"):
      ev_savunma_puanı=ev_savunma_puanı+15
      ev_hucum_puanı=ev_hucum_puanı-10
      print("değişiklikleriniz takıma yansıtıldı.")

elif(taktik=="3"):
     print("değişiklikleriniz takıma yansıtıldı")

else: print("yanlış seçim yapmış olabilirsiniz tekrak deneyin")


print("----------------------------------------------------")

if(taktik=="1"):
   for i in range(1):
      time.sleep(3)
      print("ev sahibi hızlı paslarla ileri çıktı")
      time.sleep(3)
      
      if(yari_final_1[0]['Hucum']+random.randint(1,30)+ev_hucum_puanı>yari_final_1[1]['Savunma']+random.randint(1,30)+ev_savunma_puanı):
            print("GOOOOLLL")
            time.sleep(1)
            ev_sahibi=ev_sahibi+1
            print(f"{yari_final_1[0]['Takim ismi']}={ev_sahibi}-{deplasman}={yari_final_1[1]['Takim ismi']}")
                    
  
            
   else:print(" top savunma tarafından uzaklaştırıldı")


elif(taktik=="2"): 
  for i in range(1):
      time.sleep(3)
      print("ev sahibi takım defansa yüklendi")
      time.sleep(3)
      
      if(yari_final_1[0]['Hucum']+random.randint(1,30)+ev_hucum_puanı>yari_final_1[1]['Savunma']+random.randint(1,30)+ev_savunma_puanı):
            print("GOOOOLLL")
            time.sleep(1)
            ev_sahibi=ev_sahibi+1
            print(f"{yari_final_1[0]['Takim ismi']}={ev_sahibi}-{deplasman}={yari_final_1[1]['Takim ismi']}")
           


      else:print(" top savunma tarafından uzaklaştırıldı")


print("-----------------------------------------------------------")

print("TAKTİK ZAMANI ")
print("1-) Tüm Hatlarla Saldır")
print("2-) Otobüsü Kaleye Çek")
print("3-) Dengeli Devam Et")

taktik=input("seçiminiz:")
if(taktik=="1"):
      dep_hucum_puanı=dep_hucum_puanı+15
      dep_savunma_puanı=dep_savunma_puanı-10
      print("değişiklikleriniz takıma yansıtıldı.")

elif(taktik=="2"):
      dep_savunma_puanı=dep_savunma_puanı+15
      dep_hucum_puanı=dep_hucum_puanı-10
      print("değişiklikleriniz takıma yansıtıldı.")

elif(taktik=="3"):
     print("değişiklikleriniz takıma yansıtıldı")

else: print("yanlış seçim yapmış olabilirsiniz tekrar deneyin")


print("--------------------------------------------------------")

if(taktik=="1"):
   for i in range(1):
      time.sleep(3)
      print("deplasman takımı hızlı paslarla ileri çıktı")
      time.sleep(3)
      
      if(yari_final_1[1]['Hucum']+random.randint(1,30)+dep_hucum_puanı>yari_final_1[0]['Savunma']+random.randint(1,30)+dep_savunma_puanı):
            print("GOOOOLLL")
            time.sleep(1)
            deplasman=deplasman+1
            print(f"{yari_final_1[0]['Takim ismi']}={ev_sahibi}-{deplasman}={yari_final_1[1]['Takim ismi']}")
                    
  
            
      else:print(" top savunma tarafından uzaklaştırıldı")


elif(taktik=="2"): 
  for i in range(1):
      time.sleep(3)
      print("deplasman takımı defansa yüklendi")
      time.sleep(3)
      
      if(yari_final_1[1]['Hucum']+random.randint(1,30)+dep_hucum_puanı>yari_final_1[0]['Savunma']+random.randint(1,30)+dep_savunma_puanı):
            print("GOOOOLLL")
            time.sleep(1)
            deplasman=deplasman+1
            print(f"{yari_final_1[0]['Takim ismi']}={ev_sahibi}-{deplasman}={yari_final_1[1]['Takim ismi']}")
           


      else:print(" top savunma tarafından uzaklaştırıldı")

print("------------------------------------------------")





ev_rakip=0
dep_rakip=0

ev_rakip=ev_rakip+random.randint(1,3)
dep_rakip=dep_rakip+random.randint(1,2)

print("MAÇ SONUÇLARI")
mac_skoru= print(f"{yari_final_1[0]['Takim ismi']}={ev_sahibi}-{deplasman}={yari_final_1[1]['Takim ismi']}")
mac_skoru= print(f"{yari_final_2[0]['Takim ismi']}={ev_rakip}-{dep_rakip}={yari_final_2[1]['Takim ismi']}")

print("---------------------------------------------------")

if(ev_sahibi>deplasman):
     finalist=yari_final_1[0]
     print("ilk finalist takım:" ,yari_final_1[0]['Takim ismi'])
else:
     finalist=yari_final_1[1]
     print("ilk finalist takım:",yari_final_1[1]['Takim ismi'])



if(ev_rakip>dep_rakip):
     finalist2=yari_final_2[0]
     print("ikinci finalist takım:", finalist2['Takim ismi'])

else:
     finalist2=yari_final_2[1]
     print("ikinci finalist takım:", finalist2['Takim ismi'])

print("-----------------------------------------------------------")


print(f"final karşılaşması= {finalist['Takim ismi']} vs {finalist2['Takim ismi']}")
time.sleep(2)

print("-----------------------------------------------------")

print("final karşılaşması başlıyor...")
time.sleep(2)

print("------------------------------------------------------")

final_ev_sahibi=0
final_dep=0

for i in range(1):
     print(f"{finalist['Takim ismi']} hızlı paslarla çıktı")
     time.sleep(3)
     if(finalist['Hucum']+random.randint(1,20)>finalist2['Hucum']+random.randint(1,20)):
          print("GOOOLL")
          final_ev_sahibi=final_ev_sahibi+1
          time.sleep(2)
          print(f"{finalist['Takim ismi']}={final_ev_sahibi}-{final_dep}={finalist2['Takim ismi']}")
     

     else:print("top savunma tarafından uzaklaştırıldı")

     print("------------------------------------------------------")

for i in range(1):
     print(f"{finalist2['Takim ismi']} ceza sahasında")
     time.sleep(3)
     if(finalist2['Hucum']+random.randint(1,20)>finalist['Hucum']+random.randint(1,20)):
          print("GOOOLL")
          final_dep=final_dep+1
          time.sleep(2)
          print(f"{finalist['Takim ismi']}={final_ev_sahibi}-{final_dep}={finalist2['Takim ismi']}")
     

     else:print("top savunma tarafından uzaklaştırıldı")

print("------------------------------------------------------")

for i in range(1):
     print(f"{finalist['Takim ismi']} hızlı paslarla çıktı")
     time.sleep(3)
     if(finalist['Hucum']+random.randint(1,20)>finalist2['Hucum']+random.randint(1,20)):
          print("GOOOLL")
          final_ev_sahibi=final_ev_sahibi+1
          time.sleep(2)
          print(f"{finalist['Takim ismi']}={final_ev_sahibi}-{final_dep}={finalist2['Takim ismi']}")
     

     else:print("top savunma tarafından uzaklaştırıldı")

print("------------------------------------------------------")

for i in range(1):
     print(f"{finalist2['Takim ismi']} ceza sahasında")
     time.sleep(3)
     if(finalist2['Hucum']+random.randint(1,20)>finalist['Hucum']+random.randint(1,20)):
          print("GOOOLL")
          final_dep=final_dep+1
          time.sleep(2)
          print(f"{finalist['Takim ismi']}={final_ev_sahibi}-{final_dep}={finalist2['Takim ismi']}")
     

     else:print("top savunma tarafından uzaklaştırıldı")

print("------------------------------------------------------")

print("DEVRE ARASI")
print("TAKTİK SEÇİMİ")
print("1-)MORAL KONUŞMASI")
print("2-)TAKTİK ANLATIMI")

print("------------------------------------------------------")

ekstra_hucum=0

taktik_2=input("Taktik seçiminizi yapın:")

if(taktik_2=="1"):
     ekstra_hucum=ekstra_hucum+50
     print("taktikleriniz yansıtıldı")

elif(taktik_2=="2"):
     ekstra_hucum=ekstra_hucum+40
     print("taktikleriniz yansıtıldı")

else:print("Yanlış seçim yapmış olabilirsiniz tekrar deneyin!")
     
     
for i in range(1):
     print(f"{finalist['Takim ismi']} hızlı paslarla çıktı")
     time.sleep(3)
     if(finalist['Hucum']+random.randint(1,20)+ekstra_hucum>finalist2['Hucum']+random.randint(1,20)):
          print("GOOOLL")
          final_ev_sahibi=final_ev_sahibi+1
          time.sleep(2)
          print(f"{finalist['Takim ismi']}={final_ev_sahibi}-{final_dep}={finalist2['Takim ismi']}")
     

     else:print("top savunma tarafından uzaklaştırıldı")

print("------------------------------------------------------")

print("------------------------------------------------------")

print("DEVRE ARASI")
print("TAKTİK SEÇİMİ")
print("1-)MORAL KONUŞMASI")
print("2-)TAKTİK ANLATIMI")

print("------------------------------------------------------")

ekstra_hucum=0

taktik_2=input("Taktik seçiminizi yapın:")

if(taktik_2=="1"):
     ekstra_hucum=ekstra_hucum+50
     print("taktikleriniz yansıtıldı")

elif(taktik_2=="2"):
     ekstra_hucum=ekstra_hucum+40
     print("taktikleriniz yansıtıldı")

else:print("Yanlış seçim yapmış olabilirsiniz tekrar deneyin!")

for i in range(1):
     print(f"{finalist2['Takim ismi']} ceza sahasında")
     time.sleep(3)
     if(finalist2['Hucum']+random.randint(1,20)+ekstra_hucum>finalist['Hucum']+random.randint(1,20)):
          print("GOOOLL")
          final_dep=final_dep+1
          time.sleep(2)
          print(f"{finalist['Takim ismi']}={final_ev_sahibi}-{final_dep}={finalist2['Takim ismi']}")
     

     else:print("top savunma tarafından uzaklaştırıldı")

print("------------------------------------------------------")

print("FİNAL SONUCU:")
print(f"{finalist['Takim ismi']}={final_ev_sahibi}-{final_dep}={finalist2['Takim ismi']}")














      










    
