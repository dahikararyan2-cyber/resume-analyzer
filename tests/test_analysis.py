import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import analyze

def test_analysis_returns_bounded_score():
    resume = "Python machine learning Pandas NumPy SQL scikit-learn Git project experience"
    jd = "Python machine learning Pandas NumPy SQL scikit-learn deep learning Git"
    result = analyze(resume, jd)
    assert 0 <= result["score"] <= 100
    assert "python" in result["matched"]
    assert "deep learning" in result["missing"]
