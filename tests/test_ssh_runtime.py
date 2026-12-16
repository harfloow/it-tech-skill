"""Prueba offline del CLI con un venv desechable y metadatos de paquetes ficticios."""
import hashlib
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
import venv

SOURCE = pathlib.Path(__file__).resolve().parents[1] / ".agents/skills/it-tech/scripts/setup-ssh.py"

class InstallerTest(unittest.TestCase):
    def test_check_lock(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            script = root / SOURCE.name
            shutil.copyfile(SOURCE, script)
            env = root / "env"
            venv.EnvBuilder(with_pip=True).create(env)
            python = env / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
            paths = subprocess.check_output(
                [str(python), "-I", "-B", "-c", "import sysconfig; print(sysconfig.get_path('purelib'))"],
                text=True,
            ).strip()
            site = pathlib.Path(paths)

            def dist(name, version, requires=""):
                directory = site / f"{name}-{version}.dist-info"
                directory.mkdir()
                (directory / "METADATA").write_text(
                    f"Metadata-Version: 2.1\nName: {name}\nVersion: {version}\n{requires}\n",
                    encoding="utf-8",
                )
                return directory

            (site / "paramiko.py").write_text("__version__ = '5.1.0'\n", encoding="utf-8")
            dist("paramiko", "5.1.0", "Requires-Dist: example-dep>=1")
            dep = dist("example_dep", "1.0")
            hash_arg = " --hash=sha256:" + "0" * 64
            entries = [
                "paramiko==5.1.0",
                "example-dep==1.0 ; python_version >= '3.10'",
                "example-dep==2.0 ; python_version < '3.10'",
            ]
            lock = root / "requirements-ssh.lock"
            lock.write_text("".join(line + hash_arg + "\n" for line in entries), encoding="utf-8")

            def run(*options):
                before = {p: hashlib.sha256(p.read_bytes()).digest()
                          for p in root.rglob("*") if p.is_file()}
                got = subprocess.run(
                    [sys.executable, "-B", str(script), "--env", str(env), *options],
                    capture_output=True, text=True, timeout=60,
                )
                self.assertEqual(before, {p: hashlib.sha256(p.read_bytes()).digest()
                                         for p in root.rglob("*") if p.is_file()})
                return got

            self.assertEqual(run("--check").returncode, 0)
            broken = dist("unrelated_package", "1.0", "Requires-Dist: unavailable-dep")
            result = run("--check")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("requires unavailable-dep", result.stdout)
            shutil.rmtree(broken)
            shutil.rmtree(dep)
            result = run("--check")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("example-dep: falta", result.stderr)
            dist("example_dep", "2.0")
            for options in [("--check",), ()]:
                result = run(*options)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("example-dep: instalado 2.0, esperado 1.0", result.stderr)
                self.assertNotIn("Python SSH:", result.stdout)

if __name__ == "__main__":
    unittest.main()
