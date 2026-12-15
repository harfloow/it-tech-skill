"""Install or check the optional password SSH runtime. Never handles secrets."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import venv

VERSION = "5.1.0"
DEFAULT = Path.home() / ".it-tech" / "ssh-venv"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="no writes or network")
    parser.add_argument("--env", type=Path, default=DEFAULT)
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        parser.error("Se requiere Python 3.10 o posterior.")
    target = args.env.expanduser().absolute()
    py = target / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    config = target / "pyvenv.cfg"
    if not config.is_file():
        if args.check:
            parser.exit(1, "Entorno SSH no instalado. No se realizó ningún cambio.\n")
        if target.exists() and (not target.is_dir() or any(target.iterdir())):
            parser.exit(1, "El destino existe y no es un entorno virtual vacío.\n")
        venv.EnvBuilder(with_pip=True).create(target)
    if not py.is_file():
        parser.exit(1, "Entorno SSH incompleto; no se modificó el Python global.\n")

    probe = (
        "import sys, ssl, paramiko; "
        "expected=sys.argv[1]; "
        "sys.exit(1) if paramiko.__version__ != expected else None; "
        "print('Paramiko', paramiko.__version__, '|', ssl.OPENSSL_VERSION)"
    )
    command = [str(py), "-I", "-B", "-c", probe, VERSION]
    ready = subprocess.run(command, capture_output=True, text=True, timeout=20)
    if ready.returncode:
        if args.check:
            parser.exit(1, "Paramiko no disponible en la versión esperada. No se realizó ningún cambio.\n")
        subprocess.run(
            [str(py), "-I", "-m", "pip", "--isolated", "--disable-pip-version-check",
             "install", "--no-input", "--no-cache-dir", "--only-binary=:all:",
             "--index-url", "https://pypi.org/simple", "--require-hashes",
             "-r", str(Path(__file__).with_name("requirements-ssh.lock"))],
            check=True,
            timeout=180,
        )
        subprocess.run(command, check=True, timeout=20)
    else:
        print(ready.stdout.strip())
    subprocess.run([str(py), "-I", "-B", "-m", "pip", "--disable-pip-version-check", "check"],
                   check=True, timeout=30)
    print(f"Python SSH: {py}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.SubprocessError) as error:
        sys.exit(f"No se pudo preparar o comprobar el entorno SSH: {type(error).__name__}")

