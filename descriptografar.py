import base64
import hashlib
from pathlib import Path

lab_dir = Path("teste_lab")
chave = Path("chave_lab.key").read_bytes()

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
    dados_cifrados = base64.urlsafe_b64decode(arquivo.read_bytes())
    dados_restaurados = transformar_xor(dados_cifrados, stream)
    arquivo.write_bytes(dados_restaurados)

print("Arquivos restaurados com sucesso.")