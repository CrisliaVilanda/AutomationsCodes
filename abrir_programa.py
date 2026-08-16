"""
Automação: abre um programa e um arquivo de forma INDEPENDENTE no Windows.
O arquivo não é passado como argumento do programa - cada um é aberto
separadamente, com o arquivo sendo aberto pelo aplicativo padrão associado a ele.

Os caminhos NÃO ficam fixos no código - eles são lidos do arquivo "config.json",
que deve estar na mesma pasta do script (ou do .exe, quando compilado).
Assim, para mudar os caminhos, basta editar o config.json com um bloco de notas,
sem precisar gerar um novo executável.

OBS: copie o config.json para dentro da pasta dist (junto do executável)
"""

import json
import os
import subprocess 
import sys

# ============================================================
# UTILITÁRIOS
# ============================================================


def obter_pasta_base() -> str:
    """Retorna a pasta onde está o .exe (quando compilado) ou o script .py."""
    if getattr(sys, "frozen", False):
        # Rodando como .exe gerado pelo PyInstaller
        return os.path.dirname(sys.executable)
    # Rodando como script .py normal
    return os.path.dirname(os.path.abspath(__file__))


def carregar_configuracoes() -> dict:
    """Lê o arquivo config.json e retorna os caminhos configurados."""
    caminho_config = os.path.join(obter_pasta_base(), "config.json")

    if not os.path.exists(caminho_config):
        print(f"ERRO: arquivo de configuração não encontrado em: {caminho_config}")
        sys.exit(1)

    try:
        with open(caminho_config, "r", encoding="utf-8") as arquivo:
            config = json.load(arquivo)
    except json.JSONDecodeError as erro:
        print(f"ERRO: config.json com formato inválido: {erro}")
        sys.exit(1)

    caminho_programa = config.get("caminho_programa")
    caminho_arquivo = config.get("caminho_arquivo")

    if not caminho_programa or not caminho_arquivo:
        print("ERRO: config.json precisa ter 'caminho_programa' e 'caminho_arquivo' preenchidos.")
        sys.exit(1)

    return {"caminho_programa": caminho_programa, "caminho_arquivo": caminho_arquivo}


# ============================================================
# AÇÕES
# ============================================================


def abrir_programa(caminho_programa: str) -> None:
    """Abre o programa informado."""
    try:
        subprocess.Popen([caminho_programa])
        print(f"Programa aberto com sucesso: {caminho_programa}")
    except FileNotFoundError:
        print("ERRO: programa não encontrado. Verifique o caminho configurado no config.json.")
        sys.exit(1)
    except Exception as erro:
        print(f"ERRO inesperado ao abrir o programa: {erro}")
        sys.exit(1)


def abrir_arquivo(caminho_arquivo: str) -> None:
    """Abre o arquivo informado com o aplicativo padrão do Windows, de forma independente."""
    try:
        os.startfile(caminho_arquivo)
        print(f"Arquivo aberto com sucesso: {caminho_arquivo}")
    except FileNotFoundError:
        print("ERRO: arquivo não encontrado. Verifique o caminho configurado no config.json.")
        sys.exit(1)
    except Exception as erro:
        print(f"ERRO inesperado ao abrir o arquivo: {erro}")
        sys.exit(1)
        
def abrir_timer() -> None:
    """Abre o app nativo de Relógio do Windows (aba de Timer/Temporizador)."""
    try:
        os.startfile("ms-clock:")
        print("App de Relógio (Timer) aberto com sucesso.")
    except Exception as erro:
        print(f"ERRO ao abrir o Timer do Windows: {erro}")
        # Não interrompe o script - abrir o timer é uma ação complementar


# ============================================================
# EXECUÇÃO
# ============================================================

if __name__ == "__main__":
    config = carregar_configuracoes()
    abrir_programa(config["caminho_programa"])
    abrir_arquivo(config["caminho_arquivo"])
    abrir_timer() 