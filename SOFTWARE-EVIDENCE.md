# Hatch listener · software checks

15 December 2026 · Stage: Concept (TRL 2). These are software checks on synthetic data, not a hardware or field result.

**Tested function** — Tap and peep candidate counts. All inputs are synthetic.

## Result

7 automated tests passed. The new audio tool recovered 30 injected transients and 30 injected sweeps in 12 artificial WAV files, with zero events in three fan-only files. Additional tests covered other sample rates, clipping and silence.

## Repeat the run

Run from this project directory using Python 3.13 and pytest. Use NumPy for sensor models and signal simulations, Pillow for AquaGreen, Node.js for browser parity and Drumline, and a C++17 compiler for firmware replay. The combined package includes the tested versions.

```
python -m pytest -q
python prototype.py demo synthetic
```

## Evidence still needed

Collect independently annotated incubation sessions. The proof covers event counts only. Warning lead time remains unknown.

Base revision before this release: [996bdbbadb](https://github.com/oasisagritech/oasis-hatch-listener/commit/996bdbbadb113028133fbdce78b5361877417117). See [test log](software-evidence/run.txt).
