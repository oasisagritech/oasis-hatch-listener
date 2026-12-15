import csv
from pathlib import Path
import subprocess
import sys
import wave
import numpy as np
import pytest
from prototype import analyze,synthesize,demo

def test_sequence(tmp_path):
    demo(tmp_path)
    with (tmp_path/"event-rates.csv").open() as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==12
    assert sum(int(r["peep_candidates"]) for r in rows)==30

@pytest.mark.parametrize("rate",[8000,16000,44100])
def test_on_other_recordings(tmp_path,rate):
    path=tmp_path/"unseen.wav"
    synthesize(path,817,4,rate)
    result=subprocess.check_output([sys.executable,str(Path(__file__).with_name("prototype.py")),
                                    "measure",str(path)],text=True)
    row=next(csv.DictReader(result.splitlines()))
    assert float(row["taps_per_min"])==40 and float(row["peeps_per_min"])==40

@pytest.mark.parametrize("value,quality",[(0,"silent"),(-32768,"clipped")])
def test_quality(tmp_path,value,quality):
    path=tmp_path/"fixture.wav"
    with wave.open(str(path),"wb") as f:
        f.setparams((2,2,8000,0,"NONE","NONE"))
        f.writeframes(np.full(16000,value,dtype="<i2").tobytes())
    assert analyze(path)[-1]==quality

def test_unsupported_format(tmp_path):
    path=tmp_path/"invalid.wav"
    with wave.open(str(path),"wb") as f:
        f.setparams((1,1,8000,0,"NONE","NONE"))
        f.writeframes(bytes(8000))
    with pytest.raises(ValueError):
        analyze(path)
