import subprocess
import sys
import os
import pytest

def run_script(script_name, inputs):
    """Exécute le script de l'étudiant et retourne la sortie standard."""
    process = subprocess.Popen(
        [sys.executable, script_name],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    stdout, _ = process.communicate(input="\n".join(inputs) + "\n")
    return stdout.lower()

# --- TEST EXERCICE 1 ---
@pytest.mark.skipif(not os.path.exists("profile.py"), reason="Le fichier profile.py n'a pas encore été créé.")
def test_exercise1():
    output = run_script("profile.py", ["John", "Doe", "Goma"])
    assert "welcome john doe from goma! your student account is activated." in output

# --- TEST EXERCICE 2 ---
@pytest.mark.skipif(not os.path.exists("exchange.py"), reason="Le fichier exchange.py n'a pas encore été créé.")
def test_exercise2_case1():
    output = run_script("exchange.py", ["4"])
    assert "for 4" in output and "dollars, you have 10000" in output and "fc" in output

@pytest.mark.skipif(not os.path.exists("exchange.py"), reason="Le fichier exchange.py n'a pas encore été créé.")
def test_exercise2_case2():
    output = run_script("exchange.py", ["2.5"])
    assert "for 2.5 dollars, you have 6250" in output and "fc" in output

# --- TEST EXERCICE 3 ---
@pytest.mark.skipif(not os.path.exists("biscuit.py"), reason="Le fichier biscuit.py n'a pas encore été créé.")
def test_exercise3_case1():
    output = run_script("biscuit.py", ["23", "5"])
    assert "receive: 4 packs" in output
    assert "be: 3 undistributed" in output

@pytest.mark.skipif(not os.path.exists("biscuit.py"), reason="Le fichier biscuit.py n'a pas encore été créé.")
def test_exercise3_case2():
    output = run_script("biscuit.py", ["20", "5"])
    assert "receive: 4 packs" in output
    assert "be: 0 undistributed" in output

# --- TEST EXERCICE 4 ---
@pytest.mark.skipif(not os.path.exists("exam.py"), reason="Le fichier exam.py n'a pas encore été créé.")
def test_exercise4():
    output = run_script("exam.py", ["10", "17"])
    assert "13.5" in output

# --- TEST EXERCICE 5 ---
@pytest.mark.skipif(not os.path.exists("time_calculator.py"), reason="Le fichier time_calculator.py n'a pas encore été créé.")
def test_exercise5():
    output = run_script("time_calculator.py", ["20", "18"])
    assert "14" in output
