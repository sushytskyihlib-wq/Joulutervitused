from module import *
# saada_kiri("sushytskyihlib@gmail.com", "Paljju õnne")

saajad=[]
soovid=[]
soovid=kogu_soovid()
print(soovid)
saajad=kogu_saajad()
print(saajad)
soov=genereeri_juhuslik_soov(soovid)
print(f"Juhuslik soov: {soov}")
