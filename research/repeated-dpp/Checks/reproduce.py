"""Run the bundled checks with assertions enabled. Python 3.10+, standard library only."""
from pathlib import Path
import subprocess
import sys

def main():
    here = Path(__file__).resolve().parent
    cases = "sampling pooled leave long_run sphere words envelope finite trace log palm".split()
    count = 0
    for case in cases:
        stub = "verify_" + case + ".py"
        expected = "sampling_checks.txt" if case == "sampling" else case + "_results.txt"
        output = subprocess.run([sys.executable, "-I", "-B", "-c",
                                 "import sys,runpy;sys.path.insert(0,'.');runpy.run_path(sys.argv[1],run_name='__main__')",
                                 stub], cwd=here, stdout=subprocess.PIPE, text=True,
                                encoding="utf-8", check=True).stdout
        if output.strip() != (here/expected).read_text(encoding="utf-8").strip():
            raise SystemExit(f"Output differs in {case}. Compare {stub} with {expected}.")
        count += 1
        print(f"PASS {case}", flush=True)
    print(f"{count} verification scripts agree with their recorded outputs.")
if __name__ == "__main__":
    main()
