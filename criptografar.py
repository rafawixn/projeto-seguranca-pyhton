import base64
import hashlib
import os
from pathlib import Path

lab_dir = Path("teste_lab")
chave = base64.urlsafe_b64encode(os.urandom(32))
Path("chave_lab.key").write_bytes(chave)

chave_bytes = base64.urlsafe_b64decode(chave)
stream = hashlib.sha256(chave_bytes).digest()


def transformar_xor(dados: bytes, chave_base: bytes) -> bytes:
    resultado = bytearray()
    for i, b in enumerate(dados):
        bloco = hashlib.sha256(chave_base + i.to_bytes(4, "big")).digest()
        resultado.append(b ^ bloco[i % len(bloco)])
    return bytes(resultado)


for arquivo in lab_dir.glob("*.txt"):
    if arquivo.name == "LEIA_ME_RESGATE.txt":
        continue
    dados_originais = arquivo.read_bytes()
    dados_cifrados = base64.urlsafe_b64encode(transformar_xor(dados_originais, stream))
    arquivo.write_bytes(dados_cifrados)

aviso = lab_dir / "LEIA_ME_RESGATE.txt"
aviso.write_text(
    "SIMULACAO EDUCACIONAL: Os arquivos de teste desta pasta foram cifrados.\n"
    "Para restaurar no laboratorio, execute descriptografar.py com chave_lab.key.\n",
    encoding="utf-8",
)

print("Simulacao concluida. Chave salva em chave_lab.key")