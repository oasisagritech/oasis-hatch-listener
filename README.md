# Hatch listener

**Concept (TRL 2)** · Tap and peep candidate counts: software checked on synthetic data only ([checks and limits](SOFTWARE-EVIDENCE.md)). No physical build, real data or field trial yet.

Can a microphone at an incubation tray pick up tapping and peeping over a running fan? The offline tool counts candidate sounds in saved recordings. The time to the first crack remains a field question.

The synthetic checks cover event counting. Testing with real eggs and evaluation of hatch timing are pending.

Live page and study kit: https://oasisagritech.org/products/hatch/

## First question

For Muscovy ducks (about 35 days of incubation), can a fixed sensor warn about 12 hours before the first egg cracks, without false alarms on quiet days?

## In this repo

| File | What it is |
|---|---|
| [`PLAN.md`](PLAN.md) | What the farmer gets, the hardware options, the steps and the Muscovy hatch-window study |
| [`study/farm-sheet.md`](study/farm-sheet.md) | Printable sheet for recording a hatch: questions for the farmer, setup steps, the log table |

## Run the offline sound lab

Install Python 3 and NumPy. From this directory, run:

    python prototype.py demo synthetic
    python prototype.py measure synthetic/synthetic-23-3.wav
    python -m pytest -q

Use 16-bit PCM WAV files, one or two channels, 8–96 kHz, 1–120 seconds. Each output row gives the duration, candidate counts and rates, clipped sample count and quality flag. Retain the raw audio and session times. Clipped and silent inputs require review. Opposite-phase stereo channels may cancel when averaged.

The detector compares energy between 1 and 4 kHz with the recording median. Brief broadband transients and longer concentrated sounds are counted separately. Overlapping events, a continuously active tray, changing fan tones and handling noise can defeat this rule. Use manually reviewed recordings from independent hatches before interpreting counts as animal activity or forecasting a hatch.

Part of [Oasis Agritech](https://oasisagritech.org): open, low-cost, offline farm instruments for Egypt.

## Cite

Haddad H. (2026). Hatch listener v0.2.0 [Software]. Oasis Agritech. https://doi.org/10.5281/zenodo.24847307

This DOI always resolves to the latest archived version.

## Use of AI

Much of this repository (code, designs and documentation) was produced with generative AI tools, including Anthropic's Claude, OpenAI Codex and Google Gemini, under the direction of the author. Check anything here before you rely on it. See [AI-USE.md](.github/AI-USE.md) and [how generative AI was used](https://oasisagritech.org/pricing/#ai).

[`okh.toml`](okh.toml) lists where the parts list, build instructions and design files are, in the machine-readable Open Know-How format, so that open hardware search engines and reviewers (for example under DIN SPEC 3105) can find them.

## License

- Software: MIT, see [LICENSE](LICENSE).
- Hardware design (the printable parts in [hardware/3d/](hardware/3d/)): CERN Open Hardware Licence Version 2, Permissive (CERN-OHL-P-2.0), see [LICENSE-HARDWARE.txt](LICENSE-HARDWARE.txt).
- Documentation (this README and the other written guides, protocols and data sheets): Creative Commons Attribution 4.0 (CC BY 4.0), see [LICENSE-DOCS.txt](LICENSE-DOCS.txt).

The [`LICENSES/`](LICENSES/) folder and [`REUSE.toml`](REUSE.toml) record which licence covers each file, in the machine-readable [REUSE](https://reuse.software/) format. Security problems: see [SECURITY.md](.github/SECURITY.md). Contributions: see [CONTRIBUTING.md](.github/CONTRIBUTING.md).

## 3D-printable parts

OpenSCAD source and STL files are in [`hardware/3d/`](hardware/3d/). [Turn them in 3D](https://oasisagritech.org/designs/hatch/). CAD only: not yet sliced, printed or fit-checked.
