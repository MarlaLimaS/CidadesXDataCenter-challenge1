"""Confere se o ambiente está instalado e se os módulos do projeto importam."""

import importlib

import pytest


@pytest.mark.parametrize("modulo", ["coleta", "limpeza", "indicadores", "graficos"])
def test_modulo_importa(modulo):
    importlib.import_module(f"src.data.{modulo}")


@pytest.mark.parametrize("pacote", ["matplotlib", "openpyxl", "pandas", "requests"])
def test_dependencia_instalada(pacote):
    importlib.import_module(pacote)
