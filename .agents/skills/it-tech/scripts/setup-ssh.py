"""Install or check the optional password SSH runtime. Never handles secrets."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import venv

LOCK = Path(__file__).with_name("requirements-ssh.lock")

# Parse markers and inspect metadata in the interpreter that will run SSH.
PROBE = r"""
import re
import ssl
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from pip._vendor.packaging.requirements import Requirement
from pip._vendor.packaging.utils import canonicalize_name
from pip._vendor.packaging.version import Version

expected = {}
for line in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    if not line.strip() or line.lstrip().startswith("#"):
        continue
    req = Requirement(re.split(r"\s+--hash=", line, maxsplit=1)[0].strip())
    pins = list(req.specifier)
    if req.url or req.extras or len(pins) != 1 or pins[0].operator != "==" or "*" in pins[0].version:
        raise ValueError(f"El lock debe fijar una versión exacta: {req.name}")
    if req.marker and not req.marker.evaluate():
        continue
    name = canonicalize_name(req.name)
    if name in expected:
        raise ValueError(f"Hay más de una entrada activa en el lock para {name}")
    expected[name] = Version(pins[0].version)

if "paramiko" not in expected:
    raise ValueError("El lock no fija Paramiko para este intérprete")
problems = []
for name, pin in sorted(expected.items()):
    try:
        installed = version(name)
    except PackageNotFoundError:
        problems.append(f"{name}: falta (esperado {pin})")
        continue
    if Version(installed) != pin:
        problems.append(f"{name}: instalado {installed}, esperado {pin}")
if problems:
    sys.exit("El entorno SSH no coincide con el lock:\n" + "\n".join(problems))
import paramiko
if Version(paramiko.__version__) != expected["paramiko"]:
    sys.exit("La versión importada de Paramiko no coincide con el lock")
print("Paramiko", paramiko.__version__, "|", ssl.OPENSSL_VERSION)
"""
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
    if not LOCK.is_file():
        parser.exit(1, "Falta requirements-ssh.lock. No se realizó ningún cambio.\n")
    if not config.is_file():
        if args.check:
            parser.exit(1, "Entorno SSH no instalado. No se realizó ningún cambio.\n")
        if target.exists() and (not target.is_dir() or any(target.iterdir())):
            parser.exit(1, "El destino existe y no es un entorno virtual vacío.\n")
        venv.EnvBuilder(with_pip=True).create(target)
        subprocess.run(
            [str(py), "-I", "-m", "pip", "--isolated", "--disable-pip-version-check",
             "install", "--no-input", "--no-cache-dir", "--only-binary=:all:",
             "--index-url", "https://pypi.org/simple", "--require-hashes",
             "-r", str(LOCK)],
            check=True,
            timeout=180,
        )
    if not py.is_file():
        parser.exit(1, "Entorno SSH incompleto; no se modificó el Python global.\n")

    command = [str(py), "-I", "-B", "-c", PROBE, str(LOCK)]
    ready = subprocess.run(command, capture_output=True, text=True, timeout=20)
    if ready.returncode:
        detail = ready.stderr.strip() or "Error al comprobar las dependencias."
        parser.exit(
            1,
            f"{detail}\nNo se declara listo. Para preparar otro entorno, usa --env con una ruta nueva.\n",
        )
    print(ready.stdout.strip())
    subprocess.run([str(py), "-I", "-B", "-m", "pip", "--disable-pip-version-check", "check"],
                   check=True, timeout=30)
    print(f"Python SSH: {py}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.SubprocessError) as error:
        sys.exit(f"No se pudo preparar o comprobar el entorno SSH: {type(error).__name__}")

