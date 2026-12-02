# -*- coding: utf-8 -*-
"""
Macro Recorder — instalador local (sem venv, sem .exe, sem admin).

Baixa as dependências para a pasta local `deps/` ao lado deste arquivo,
usando o `pip` do Python que você já tem instalado. Depois é só dar
duplo-clique em `run.pyw`.

Por que isso evita o SmartScreen/Defender "exacerbado"?
  - Nada de .exe desconhecido: roda com o python.exe que já está na
    máquina (reputação Microsoft/Python).
  - As libs vêm do PyPI (reputação estabelecida) e ficam em pasta local.
  - Sem certificado de assinatura, sem admin, sem política de venv.

Uso (uma única vez):
    python instalar.py
Depois, para usar:
    duplo-clique em run.pyw
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

# Dependências de runtime da GUI + gravador/replay.
# (Mesmo do pyproject.toml, centralizado aqui para o instalador local.)
DEPS = [
    "pyautogui>=0.9.54",
    "pynput>=1.7.6",
    "Pillow>=10.0",
    "mss>=9.0",
    "openpyxl>=3.1",
    "pyperclip>=1.8",
    "opencv-python>=4.8",
    "numpy>=1.26",
    "pywin32>=306",
    # GUI (customtkinter puxa darkdetect automaticamente)
    "customtkinter>=5.2",
]

ROOT = Path(__file__).resolve().parent
DEPS_DIR = ROOT / "deps"


def _banner(msg: str) -> None:
    print("\n" + "=" * 60)
    print(msg)
    print("=" * 60)


def _check_python() -> None:
    ver = sys.version_info
    if ver < (3, 10):
        sys.exit(
            f"Python {ver.major}.{ver.minor} detectado. O Macro Recorder "
            "requer Python >= 3.10.\n"
            "Baixe em https://www.python.org/downloads/ (marque "
            '"Add python.exe to PATH" na instalação).'
        )
    print(f"OK: Python {ver.major}.{ver.minor}.{ver.micro}")


def main() -> int:
    _banner("Macro Recorder — instalador local")
    print(f"Raiz do projeto : {ROOT}")
    print(f"Pasta das libs  : {DEPS_DIR}")
    _check_python()

    # Garante que o pip existe.
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            check=True,
            stdout=subprocess.DEVNULL,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        sys.exit(
            "O módulo 'pip' não está disponível no Python atual.\n"
            "Reinstale o Python marcando 'pip' / ou rode:  python -m ensurepip"
        )

    # Cria a pasta deps/ e instala as dependências DENTRO dela, usando o
    # --target para não poluir o site-packages do sistema (portável).
    DEPS_DIR.mkdir(exist_ok=True)
    _banner("Instalando dependências (pode levar alguns minutos)")
    cmd = [
        sys.executable,
        "-m",
        "pip",
        "install",
        "--target",
        str(DEPS_DIR),
        "--upgrade",
        *DEPS,
    ]
    print("$ " + " ".join(cmd))
    ret = subprocess.call(cmd)
    if ret != 0:
        sys.exit(
            "\nA instalação de dependências falhou (código "
            f"{ret}).\n"
            "Causas comuns: sem internet, proxy corporativo bloqueando "
            "o PyPI, ou Python incompleto.\n"
            "Tente de novo, ou verifique a rede."
        )

    # Valida: tenta importar o principal a partir de deps/ + src/.
    _banner("Validando")
    probe = (
        "import sys; sys.path.insert(0, r'{deps}'); "
        "sys.path.insert(0, r'{src}'); "
        "import pyautogui, pynput, PIL, mss, openpyxl, cv2, numpy, "
        "customtkinter; "
        "print('  OK: todas as dependências importam.')"
    ).format(deps=DEPS_DIR, src=ROOT / "src")
    ret = subprocess.call([sys.executable, "-c", probe])
    if ret != 0:
        print("\nAVISO: a validação de imports falhou. "
              "As libs foram baixadas, mas algo não importou.\n"
              "Rode:  python instalar.py   (de novo)")
        return 1

    _banner("TUDO PRONTO!")
    print("Para usar o Macro Recorder:")
    print("   • Dê DUPLO-CLIQUE em  run.pyw   (na raiz do projeto)")
    print("   • ou rode:            python run.pyw")
    print("\nPara gravar/parar:  F9  (iniciar)  •  F9 de novo  (parar)")
    print("\nNenhum .exe foi criado — não há nada para o SmartScreen "
          "bloquear.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
