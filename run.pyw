# -*- coding: utf-8 -*-
"""
Macro Recorder — atalho de duplo-clique (GUI).

Abre a interface gráfica direto, SEM janela de console.
Uso:
  1. Dê duplo-clique neste arquivo (ou: python run.pyw)
  2. A GUI abre. F9 inicia/para a gravação.

Requisito: as dependências instaladas. Rode ANTES `python instalar.py`
uma única vez (ele baixa tudo para a pasta `deps/` local — sem venv,
sem mexer no Python do sistema, sem .exe).

Por que .pyw e não .exe?  Um .pyw roda com o Python já instalado na
máquina (que o Defender já conhece e confia). Não é um executável
"desconhecido", então o SmartScreen não o bloqueia.
"""
import os
import sys
from pathlib import Path

# Garante que o pacote `macro_recorder` (em src/) seja importável,
# mesmo quando rodado a partir da raiz do repositório.
_SRC = Path(__file__).resolve().parent / "src"
if _SRC.is_dir():
    sys.path.insert(0, str(_SRC))

# Se as deps estiverem em ./deps (instalador local), adiciona ao caminho.
_DEPS = Path(__file__).resolve().parent / "deps"
if _DEPS.is_dir():
    sys.path.insert(0, str(_DEPS))


def main() -> int:
    try:
        from macro_recorder.gui import main as gui_main
    except ImportError as exc:  # pragma: no cover
        import tkinter as tk
        from tkinter import messagebox

        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(
            "Macro Recorder — falta dependência",
            f"Não consegui importar o app:\n\n{exc}\n\n"
            "Rode ANTES (uma vez):\n    python instalar.py\n\n"
            "e depois dê duplo-clique em run.pyw de novo.",
        )
        return 1
    return int(gui_main() or 0)


if __name__ == "__main__":
    sys.exit(main())
