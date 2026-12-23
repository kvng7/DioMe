import os
import subprocess
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("bambu-studio")

BAMBU_EXE = r"C:\Program Files\Bambu Studio\bambu-studio.exe"


@mcp.tool()
def abrir_no_bambu(caminho_arquivo: str) -> str:
    """Abre um arquivo .stl, .obj ou .3mf diretamente na interface do Bambu Studio."""
    if not os.path.exists(BAMBU_EXE):
        return f"Erro: Bambu Studio não encontrado em {BAMBU_EXE}."
    if not os.path.exists(caminho_arquivo):
        return f"Erro: Arquivo não encontrado em {caminho_arquivo}."

    subprocess.Popen([BAMBU_EXE, caminho_arquivo])
    return f"Abrindo '{os.path.basename(caminho_arquivo)}' no Bambu Studio."


@mcp.tool()
def fatiar_para_3mf(
    caminho_entrada: str,
    pasta_saida: str = "",
) -> str:
    """Fatia um arquivo .stl ou .3mf usando o CLI do Bambu Studio e exporta um .3mf fatiado."""
    if not os.path.exists(BAMBU_EXE):
        return f"Erro: Bambu Studio não encontrado em {BAMBU_EXE}."
    if not os.path.exists(caminho_entrada):
        return f"Erro: Arquivo não encontrado em {caminho_entrada}."

    nome_base = os.path.splitext(os.path.basename(caminho_entrada))[0]
    if not pasta_saida:
        pasta_saida = os.path.dirname(os.path.abspath(caminho_entrada))

    os.makedirs(pasta_saida, exist_ok=True)
    saida_3mf = os.path.join(pasta_saida, f"{nome_base}_fatiado.3mf")

    comando = [
        BAMBU_EXE,
        "--slice",
        "0",
        "--export-3mf",
        saida_3mf,
        caminho_entrada,
    ]

    resultado = subprocess.run(
        comando, capture_output=True, text=True, timeout=180
    )

    if resultado.returncode != 0:
        return (
            f"Falha ao fatiar.\nStderr: {resultado.stderr}\n"
            f"Stdout: {resultado.stdout}"
        )

    return (
        f"Fatiamento concluído com sucesso!\nArquivo gerado: {saida_3mf}\n"
        f"Log: {resultado.stdout.strip() or 'OK'}"
    )


if __name__ == "__main__":
    mcp.run()
