"""Nas páginas de taxas o botão do alto convida a simular; nas demais páginas internas ele continua sendo "voltar"."""
import glob
import os

SAIDA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "paginas_seo")
DE_TAXAS = {"taxas-por-banco.html", "taxas-de-referencia.html"}


def _ler(caminho):
    with open(caminho, encoding="utf-8") as f:
        return f.read()


def test_botao_do_alto_das_paginas_de_taxas():
    vistas = 0
    for caminho in glob.glob(os.path.join(SAIDA, "*.html")):
        html = _ler(caminho)
        if 'class="volta"' not in html:
            continue
        if os.path.basename(caminho) in DE_TAXAS:
            vistas += 1
            assert 'class="btn-volta btn-simular" href="/#simulador" data-volta>Simular agora' in html, caminho
        else:
            assert 'class="btn-volta" href="/#simulador" data-volta>' in html and "btn-simular" not in html, caminho
    assert vistas >= 1
