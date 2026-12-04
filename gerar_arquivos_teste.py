from pathlib import Path

lab_dir = Path("teste_lab")
lab_dir.mkdir(exist_ok=True)

for i in range(1, 4):
    arquivo = lab_dir / f"documento_{i}.txt"
    arquivo.write_text(
        f"Conteudo ficticio de teste numero {i} para simulacao educacional.\n",
        encoding="utf-8",
    )

print("Arquivos de teste criados em teste_lab/")