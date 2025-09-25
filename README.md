# PrtSc OCR

Este script captura uma captura de tela (screenshot) com seleção de região e executa OCR (Reconhecimento Óptico de Caracteres), retornando o texto.

## Requisitos

- Python 3
- spectacle (ferramenta de captura de tela do KDE)
- tesseract (para OCR)
- xclip (para área de transferência)

Instale as dependências de sistema:
```bash
sudo dnf5 install spectacle tesseract xclip
```

Instale as dependências Python:
```bash
pip install --user -r requirements.txt
```

## Uso

Execute o script:
```bash
python3 main.py
```

O script abrirá a interface do Spectacle para você selecionar a região, depois fará o OCR e copiará o texto para a área de transferência, exibindo uma notificação.

## Atalho para a tecla PrtSc

Para vincular este script à tecla Print (PrtSc), use os atalhos globais do KDE Plasma.

Em Configurações do Sistema > Atalhos > Atalhos Personalizados, crie um novo atalho global com o comando:
```
python3 /home/kaiman/Repos/Meus/prtsc-ocr/main.py
```
Associe à alguma tecla que não tenha função ou alguma combinação inexistente como L-Alt + PrtSc.

Se o caminho do projeto for diferente, ajuste o caminho no comando acima.