# -*- coding: utf-8 -*-
"""Runtime hook: injeta _internal/site-packages no sys.path do .exe.

O PyInstaller onedir coloca os 'datas' em <EXE>/_internal/, e o site.py do
bootloader adiciona o _MEIPASS (= _internal/) ao sys.path. Mas a pasta
'_internal/site-packages/' (onde as deps do bundle ficam, via datas da spec)
NAO entra no sys.path automaticamente — 'import customtkinter' procuraria
em _internal/customtkinter (nao existe) e falharia com ModuleNotFoundError,
mesmo que _internal/site-packages/customtkinter exista.

Este hook, rodado ANTES do script principal (gui.py), resolve o caminho do
site-packages do bundle de forma robusta (frozen onedir: _MEIPASS/site-packages;
dev: nao faz nada) e o insere no sys.path.
"""
import os
import sys
from pathlib import Path


def _frozen_root() -> Path | None:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return None


root = _frozen_root()
if root is not None:
    # _internal/site-packages  (as deps do bundle)
    sp = root / "site-packages"
    if sp.is_dir():
        p = str(sp)
        if p not in sys.path:
            sys.path.insert(0, p)
