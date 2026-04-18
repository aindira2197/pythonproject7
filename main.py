class SozTopuvchi:
    def __init__(self, matn):
        self.matn = matn
        self.sozlar = matn.split()

    def eng_uzun_soz(self):
        eng_uzun = max(self.sozlar, key=len)
        return eng_uzun

    def eng_qisqa_soz(self):
        eng_qisqa = min(self.sozlar, key=len)
        return eng_qisqa

    def soz_uzunligi(self, soz):
        return len(soz)

    def barcha_sozlar(self):
        return self.sozlar

    def eng_uzun_soz_uzunligi(self):
        return len(self.eng_uzun_soz())

    def eng_qisqa_soz_uzunligi(self):
        return len(self.eng_qisqa_soz())

    def statistika(self):
        print("Barcha so'zlar: ", self.barcha_sozlar())
        print("Eng uzun so'z: ", self.eng_uzun_soz())
        print("Eng uzun so'z uzunligi: ", self.eng_uzun_soz_uzunligi())
        print("Eng qisqa so'z: ", self.eng_qisqa_soz())
        print("Eng qisqa so'z uzunligi: ", self.eng_qisqa_soz_uzunligi())

def asosiy():
    matn = "Bu yerda sizning matningiz bo'lishi kerak"
    topuvchi = SozTopuvchi(matn)
    topuvchi.statistika()

asosiy()