import hashlib
from mosca_seguranca import MoscaSeguranca
class Scanner:
 def __init__(self): self.mosca=MoscaSeguranca(); self.conhecidos=set()
 def registrar(self,h): self.conhecidos.add(h)
 def verificar(self,nome,dados,origem="oficial"):
  h=hashlib.sha256(dados).hexdigest(); risco=0
  if nome.lower().endswith((".pdf.exe",".jpg.exe",".doc.exe")): risco+=50
  if origem!="oficial": risco+=30
  if h not in self.conhecidos: risco+=20
  bloquear=risco>=50
  if bloquear: self.mosca.vigiar("scanner-auto","bloqueio")
  return {"hash":h,"risco":risco,"bloquear":bloquear,"quarentena":bloquear}
if __name__=="__main__": print(Scanner().verificar("fatura.pdf.exe",b"x","desconhecida"))
