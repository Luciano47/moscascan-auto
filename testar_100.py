from scanner import Scanner
ok=0
for i in range(50):
 s=Scanner(); ok+=s.verificar(f"f{i}.pdf.exe",bytes([i]),"x")["bloquear"]
for i in range(50):
 s=Scanner(); d=bytes([i]); import hashlib; s.registrar(hashlib.sha256(d).hexdigest()); ok+=not s.verificar("ok.bin",d)["bloquear"]
print(f"{ok}/100")
