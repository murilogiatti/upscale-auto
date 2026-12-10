import sys

import pytest

from upscale_auto import get_platform_info, planejar_saidas, validar_modelo_escala


def test_validar_modelo_escala_x4plus_4x_ok():
    assert validar_modelo_escala("realesrgan-x4plus", 4) is None
    assert validar_modelo_escala("realesrgan-x4plus-anime", 4) is None


def test_validar_modelo_escala_x4plus_2x_erro():
    erro = validar_modelo_escala("realesrgan-x4plus", 2)
    assert erro is not None
    assert "4x" in erro
    assert "-m realesr-animevideov3" in erro


def test_validar_modelo_escala_outro_modelo_2x_ok():
    assert validar_modelo_escala("realesr-animevideov3", 2) is None
    assert validar_modelo_escala("realesr-animevideov3", 4) is None


def test_planejar_saidas_sem_colisao():
    plano = planejar_saidas(["a.png", "b.jpg"], 4, "png")
    assert plano == [
        ("a.png", "a_upscaled_4x.png"),
        ("b.jpg", "b_upscaled_4x.png"),
    ]


def test_planejar_saidas_com_colisao_case_insensitive():
    plano = planejar_saidas(["foto.png", "foto.jpg", "Foto.WEBP"], 4, "png")
    assert plano == [
        ("foto.png", "foto_upscaled_4x.png"),
        ("foto.jpg", "foto_upscaled_4x_(1).png"),
        ("Foto.WEBP", "Foto_upscaled_4x_(2).png"),
    ]


def test_planejar_saidas_nao_sobrescreve_destino(tmp_path):
    (tmp_path / "foto_upscaled_4x.png").write_bytes(b"existente")
    (tmp_path / "foto_upscaled_4x_(1).png").write_bytes(b"existente2")

    plano = planejar_saidas(["foto.png", "foto.jpg"], 4, "png", output_dir=str(tmp_path))
    assert plano == [
        ("foto.png", "foto_upscaled_4x_(2).png"),
        ("foto.jpg", "foto_upscaled_4x_(3).png"),
    ]


@pytest.mark.parametrize(
    "platform_value,expected",
    [
        ("linux", "linux"),
        ("linux2", "linux"),
        ("win32", "win32"),
        ("darwin", "darwin"),
    ],
)
def test_get_platform_info_suportadas(monkeypatch, platform_value, expected):
    monkeypatch.setattr(sys, "platform", platform_value)
    assert get_platform_info() == expected


def test_get_platform_info_nao_suportada(monkeypatch):
    monkeypatch.setattr(sys, "platform", "freebsd12")
    with pytest.raises(NotImplementedError):
        get_platform_info()
