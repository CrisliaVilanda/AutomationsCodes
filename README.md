# Automação: Abrir Programa + Arquivo (Para Windows)

Este projeto é um script em Python que, ao ser executado, abre um **programa** e um **arquivo** de forma independente um do outro. Depois de pronto, ele pode ser transformado em um `.exe` para rodar sem precisar do Python instalado.

---

## 📁 Arquivos do projeto

| Arquivo | Para que serve |
|---|---|
| `abrir_programa.py` | Script principal — a automação em si |
| `config.json` | Onde você configura os caminhos do programa e do arquivo |
| `requirements.txt` | Lista de dependências do projeto |

---

## ✅ Pré-requisitos

- Windows
- [Python 3.12](https://www.python.org/downloads/) instalado (versão estável)
  - Durante a instalação, marque a opção **"Add Python to PATH"**

Para conferir se o Python está instalado, abra o **Prompt de Comando** e digite:
```
python --version
```

---

## 🚀 Passo a passo — primeira configuração

### 1. Coloque todos os arquivos na mesma pasta
`abrir_programa.py`, `config.json`, `requirements.txt` e `setup_venv.bat` devem estar juntos, na mesma pasta.

### 2. Crie o ambiente virtual (venv)
```
python -m venv suaenv
```

Depois:
- Instale as dependênciasdo `requirements.txt`

> A venv evita que as dependências deste projeto se misturem com outras coisas instaladas no seu computador.

### 3. Configure os caminhos no `config.json`
Abra o `config.json` com o **Bloco de Notas** e preencha os dois campos:

```json
{
  "caminho_programa": "C:\\CAMINHO\\PARA\\O\\PROGRAMA.EXE",
  "caminho_arquivo": "C:\\CAMINHO\\PARA\\O\\ARQUIVO.EXT"
}
```

- **`caminho_programa`**: caminho completo do programa que deve abrir.
  Exemplo: `"C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE"`
- **`caminho_arquivo`**: caminho completo do arquivo que deve abrir (ele abre no programa padrão do Windows para aquele tipo de arquivo, sem relação com o programa acima).
  Exemplo: `"C:\\Users\\SeuUsuario\\Documents\\relatorio.pdf"`

⚠️ **Atenção:** no JSON, toda barra `\` do caminho do Windows deve ser escrita como `\\` (barra dupla).

---

## ▶️ Como testar o script (sem gerar o .exe ainda)

1. Ative a venv:
   ```
   venv\Scripts\activate.bat
   ```
2. Rode o script:
   ```
   python abrir_programa.py
   ```

Se tudo estiver certo, o programa e o arquivo configurados no `config.json` vão abrir.

---

## 📦 Como gerar o executável (.exe)

Com a venv ativada (passo acima), rode:
```
pyinstaller --onefile --noconsole abrir_programa.py
```

- `--onefile`: gera um único arquivo `.exe`
- `--noconsole`: não mostra janela de terminal ao executar (remova essa opção se quiser ver mensagens de erro)

O executável vai aparecer em:
```
dist\abrir_programa.exe
```

### Importante: copie o `config.json` para a pasta `dist`
O `.exe` **não guarda os caminhos dentro dele** — ele lê o `config.json` toda vez que roda. Por isso, copie o `config.json` para dentro da pasta `dist`, ao lado do `abrir_programa.exe`.

Estrutura final que deve ficar pronta para uso:
```
dist/
 ├── abrir_programa.exe
 └── config.json
```

---

## 🔄 Quando preciso gerar um novo .exe?

| Situação | Precisa gerar novo .exe? |
|---|---|
| Mudou o caminho do programa ou do arquivo | ❌ Não — só edite o `config.json` |
| Mudou a lógica do script (nova função, novo comportamento) | ✅ Sim — rode o `pyinstaller` de novo |

---

## 🛠️ Solução de problemas

**"ERRO: arquivo de configuração não encontrado"**
→ O `config.json` não está na mesma pasta do `.exe` (ou do `.py`, se estiver testando).

**"ERRO: programa não encontrado" / "ERRO: arquivo não encontrado"**
→ O caminho digitado no `config.json` está errado ou o arquivo/programa foi movido. Confira o caminho exato clicando com o botão direito no arquivo → **Propriedades** → campo "Local".

**"config.json com formato inválido"**
→ Alguma vírgula, aspas ou chave `{ }` foi apagada sem querer ao editar. Compare com o modelo mostrado neste README.

---

## 📌 Resumo rápido

1. Edite `config.json` com os caminhos corretos.
2. Teste com `python abrir_programa.py`.
3. Gere o `.exe` com `pyinstaller --onefile --noconsole abrir_programa.py`.
4. Copie `config.json` para dentro da pasta `dist`.
