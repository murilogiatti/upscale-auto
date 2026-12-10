# Upscale-Auto

Um script Python multiplataforma para automatizar o processo de upscale **apenas de imagens** (`.png`, `.jpg`, `.jpeg`, `.webp`) usando o [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN). Ele amplifica suas imagens em 2x ou 4x, mantendo a qualidade, e permite salvar nos formatos `png`, `jpg` ou `webp`.

## ✨ Funcionalidades

- **Multiplataforma:** Funciona em Linux, Windows e macOS.
- **Setup Automático:** Baixa e configura automaticamente a versão correta do Real-ESRGAN para o seu sistema na primeira execução.
- **Upscale em Lote:** Processa todas as imagens de uma pasta de uma só vez.
- **Configurável:** Permite escolher o fator de escala (2x/4x) e o formato de saída (png/jpg/webp).
- **Sem Sobrescrita:** Arquivos existentes na pasta de saída nunca são sobrescritos; em caso de conflito, é adicionado um sufixo `_(n)` antes da extensão.

## 🚀 Requisitos

- Python 3.8+

## ⚙️ Instalação

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/murilogiatti/upscale-auto.git
    cd upscale-auto
    ```

2.  **Crie um ambiente virtual e instale as dependências:**
    ```bash
    python -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

## 📖 Como Usar

O script é executado via linha de comando.

### Exemplo: Upscale 4x para JPG

```bash
python upscale_auto.py -i ./pasta_de_imagens -o ./pasta_de_saida -s 4 -f jpg
```

### Argumentos

| Argumento | Atalho | Descrição | Padrão |
| :--- | :--- | :--- | :--- |
| `--input` | `-i` | **(Obrigatório)** Pasta contendo as imagens de entrada. | - |
| `--output`| `-o` | **(Obrigatório)** Pasta para salvar as imagens processadas. | - |
| `--scale` | `-s` | Fator de escala para o upscale (`2` ou `4`). | `4` |
| `--format`| `-f` | Formato da imagem de saída (`png`, `jpg`, `webp`). | `png` |
| `--model` | `-m` | Modelo do Real-ESRGAN a ser usado. | `realesrgan-x4plus` |
| `--install-dir`| | Diretório para instalar/procurar o Real-ESRGAN. | `~/.local/bin` |

### Regra de Modelo e Escala

- Os modelos da família `x4plus` (como o padrão `realesrgan-x4plus`) suportam **apenas escala 4x**.
- Para usar escala **2x**, informe `-m realesr-animevideov3` (ex.: `python upscale_auto.py -i ./entrada -o ./saida -s 2 -m realesr-animevideov3`).

## 🧪 Testes

```bash
pip install pytest
pytest -q
```
