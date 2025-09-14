import zipfile
import os

def gerar_zip(pasta, destino_zip):
    with zipfile.ZipFile(destino_zip, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(pasta):
            for file in files:
                caminho_completo = os.path.join(root, file)
                caminho_relativo = os.path.relpath(caminho_completo, pasta)
                zipf.write(caminho_completo, caminho_relativo)
    print(f"\n✅ Arquivo ZIP criado em: {destino_zip}")

if __name__ == "__main__":
    pasta_origem = input("👉 Digite o caminho completo da pasta que deseja compactar: ").strip()

    if not os.path.exists(pasta_origem):
        print(f"\n❌ Erro: a pasta '{pasta_origem}' não existe!")
    else:
        nome_zip = os.path.basename(pasta_origem.rstrip("\\/")) + ".zip"
        destino_zip = os.path.join(os.path.dirname(pasta_origem), nome_zip)
        gerar_zip(pasta_origem, destino_zip)
