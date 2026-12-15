"""Offline tray recording analysis. Counts candidate transients and sustained narrowband sounds."""
import argparse
import csv
from pathlib import Path
import sys
import wave
import numpy as np

FIELDS=["recording","origin","duration_s","tap_candidates","peep_candidates",
        "taps_per_min","peeps_per_min","clipped_samples","quality"]

def event_runs(active):
    bounds=np.flatnonzero(np.diff(np.r_[False,active,False].astype(int)))
    return bounds.reshape(-1,2)

def detect(samples,rate):
    """Use 10 ms windows and a recording-specific background in the 1–4 kHz band."""
    size=round(rate*0.01)
    frames=samples[:len(samples)//size*size].reshape(-1,size)
    freq=np.fft.rfftfreq(size,1/rate)
    band=(freq>=1000)&(freq<4000)
    spectrum=np.abs(np.fft.rfft(frames*np.hanning(size),axis=1)[:,band])**2
    energy=spectrum.sum(axis=1)
    active=energy>max(1e-6,15*np.median(energy))
    concentration=spectrum.max(axis=1)/np.maximum(energy,1e-12)
    taps=peeps=0
    for start,end in event_runs(active):
        length=end-start
        focus=np.median(concentration[start:end])
        if 1<=length<=4 and focus<0.45:
            taps+=1
        if 6<=length<=45 and focus>0.35:
            peeps+=1
    return taps,peeps

def analyze(path,origin="unverified"):
    with wave.open(str(path),"rb") as stream:
        rate=stream.getframerate()
        channels=stream.getnchannels()
        n=stream.getnframes()
        if stream.getsampwidth()!=2 or channels not in (1,2) or not 8000<=rate<=96000:
            raise ValueError("Use 16-bit mono or stereo PCM WAV at 8–96 kHz")
        if not rate<=n<=rate*120:
            raise ValueError("Use a 1–120 second recording")
        raw=np.frombuffer(stream.readframes(n),dtype="<i2")
    if len(raw)!=n*channels:
        raise ValueError("Truncated WAV")
    clipped=int(np.count_nonzero((raw>=32767)|(raw<=-32768)))
    samples=raw.reshape(-1,channels).mean(axis=1)/32768
    duration=n/rate
    taps,peeps=detect(samples,rate)
    quality="clipped" if clipped else ("silent" if not np.any(samples) else "review")
    return [path.name,origin,duration,taps,peeps,round(60*taps/duration,3),
            round(60*peeps/duration,3),clipped,quality]

def synthesize(path,seed,count,rate=16000):
    rng=np.random.default_rng(seed)
    t=np.arange(rate*6)/rate
    audio=0.06*np.sin(2*np.pi*(85+seed%30)*t)+0.018*np.sin(2*np.pi*50*t)
    audio+=rng.normal(0,0.004,len(t))
    for index in range(count):
        start=int(rate*(0.31+index*0.92+rng.uniform(-0.05,0.05)))
        width=int(0.012*rate)
        audio[start:start+width]+=rng.normal(0,0.18,width)*np.hanning(width)
        start+=int(rate*0.3)
        u=np.arange(int(rate*0.14))/rate
        sweep=(1650+seed%600)*u+1100*u**2
        audio[start:start+len(u)]+=0.19*np.hanning(len(u))*np.sin(2*np.pi*sweep)
    with wave.open(str(path),"wb") as stream:
        stream.setparams((1,2,rate,0,"NONE","NONE"))
        stream.writeframes((np.clip(audio,-1,1)*32767).astype("<i2").tobytes())

def demo(dest):
    dest.mkdir(parents=True,exist_ok=True)
    with (dest/"event-rates.csv").open("w",newline="",encoding="utf8") as f:
        writer=csv.writer(f)
        writer.writerow(FIELDS+["injected_taps","injected_peeps"])
        for seed in (23,137,421):
            for count in (0,1,3,6):
                path=dest/f"synthetic-{seed}-{count}.wav"
                synthesize(path,seed,count)
                row=analyze(path,"synthetic")
                writer.writerow(row+[count,count])
                if row[3:5]!=[count,count] or row[-1]!="review":
                    raise ValueError(f"Failed synthetic event counts for {path.name}")
    print("12 synthetic WAVs checked, including three fan-only controls")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest="action",required=True)
    commands.add_parser("demo").add_argument("folder",type=Path)
    commands.add_parser("measure").add_argument("files",type=Path,nargs="+")
    args=parser.parse_args()
    if args.action=="demo":
        demo(args.folder)
    else:
        rows=[analyze(path) for path in args.files]
        writer=csv.writer(sys.stdout,lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(rows)
