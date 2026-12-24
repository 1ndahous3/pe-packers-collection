"""Static checks for the native matrix. No fixture is executed."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import shutil
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
spec = spec_from_file_location("fixture_matrix", ROOT / "tools/fixture_matrix.py")
matrix = module_from_spec(spec)
spec.loader.exec_module(matrix)


class MatrixTests(unittest.TestCase):
    def test_input_and_wrapper_are_separate(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work) / "example"
            version = folder / "packed-fixtures/1"
            case = version / "fixture-arm64-exe"
            case.mkdir(parents=True)
            shutil.copyfile(ROOT / "fixtures/bin/x86/basic.exe", case / "bundle.exe")
            managed = version / "fixture-net10.0-arm64-exe"
            managed.mkdir()
            (managed / "packed.exe").touch()
            self.assertEqual(matrix.inventory([folder]), {
                ("example", "1", "exe", "bundle.exe"): {"arm64": "x86"},
            })

    def test_incomplete_profiles_with_equal_counts(self):
        rows = {
            ("example", "1", "exe", "common.exe"): {a: a for a in matrix.ARCHES},
            ("example", "1", "exe", "zip.exe"): {"x86": "amd64", "amd64": "amd64"},
            ("example", "1", "exe", "rar.exe"): {"arm64": "arm64"},
            ("example", "2", "exe", "zip.exe"): {"arm64": "arm64"},
        }
        lines = list(matrix.render(rows, variants=True, gaps=True))
        self.assertEqual([line.split("\t")[1:] for line in lines[1:]], [
            ["1", "exe", "rar.exe", "-", "-", "arm64"],
            ["1", "exe", "zip.exe", "amd64", "amd64", "-"],
            ["2", "exe", "zip.exe", "-", "-", "arm64"],
        ])
        self.assertEqual(list(matrix.render(rows, gaps=True))[1].split("\t")[-3:],
                         ["amd64", "amd64", "arm64"])

    def test_invalid_pe_is_not_counted(self):
        with tempfile.TemporaryDirectory() as work:
            case = Path(work) / "example/packed-fixtures/1/fixture-arm64-dll"
            case.mkdir(parents=True)
            (case / "packed.dll").write_bytes(b"MZ")
            with self.assertRaisesRegex(ValueError, "packed.dll"):
                matrix.inventory([Path(work) / "example"])


if __name__ == "__main__":
    unittest.main()
