# Hatch listener: first plan (draft)

Status: draft for Hicham to review. Nothing here is built yet.

## What the farmer gets

A small listener sits against the incubator tray. In the last days before hatching it shows one of three messages:

- **Quiet:** no hatching sounds yet.
- **Starting:** tapping and peeping heard. Hatching likely within about a day. Keep the incubator closed and humidity up.
- **Hatching:** strong, steady activity. Get the brooder ready.

The point: the farmer knows when the hatch is coming without opening the incubator. Every opening loses heat and humidity, and that hurts the hatch. This matters most for Muscovy ducks, whose eggs take about 35 days, longer than chickens (21) or other ducks (28). That makes the end hard to time.

Before hatching, the duckling breaks into the air space inside the shell. You can then hear it breathing, peeping and tapping, usually about a day before the shell is first cracked from outside. Our first job is to check whether a cheap microphone can pick that up over fan and heater noise.

## What it is built from (cheapest first)

| Option | Cost | Notes |
|---|---|---|
| Old phone + voice recorder app, outside a glass/plastic window or with a cable mic inside | almost free | Good enough for the study. No new code needed to record. |
| Raspberry Pi + USB microphone | low | Same setup as the chicken-sounds project. Can show the message on a small screen. |
| Small piezo disc (contact sensor) taped under the tray | very low | Picks up tapping through the tray, ignores most air noise. Worth testing next to the mic. |

Inside an incubator it is about 37.5 °C and humid, and more humid at the end. Anything placed inside must survive that, or stay outside with only the cable or the sensor going in.

## What we reuse

The chicken-sounds project (`oasis-chicken-sounds-monitoring`) already has:

- `monitor.py`: reads a recording and measures how loud it is, how "busy" the sound is, and whether the mic was overloaded.
- `evaluate.py`: tests a detector fairly, by always checking it on a recording session it has never seen.
- A field-log method: one ID per recording session, a fingerprint for every file, and hand notes kept with them.

We copy that approach and add measures that suit hatching: short taps (clicks) per minute and peeps per minute.

## Steps

1. **Offline sound lab with made-up recordings.** Build fake recordings: incubator fan and heater hum, plus taps and peeps added at known times, getting more frequent as "hatch" nears. The detector must find them. That proves the software works before any eggs are involved. Runs on a PC, no internet.
2. **Holder drawings.** A simple printable or hand-made holder that keeps the mic or piezo in the same place for every hatch.
3. **Muscovy hatch-window study** (below).
4. **Website page and build kit** on oasisagritech.org, only after the study shows it works, and only with Hicham's OK.

## The Muscovy study (first version)

**Question:** Can a fixed sensor at the tray warn at least about 12 hours before the first duckling cracks the shell, without false alarms on days when nothing is happening?

**Setup**
- At least 3 separate hatches (more is better), ideally on 2 farms or in 2 incubators.
- Same sensor, same place, same settings every time.
- Record from about day 30 until the hatch is over (around day 36).
- Record a few hours of the empty incubator running, and a tray of clear (infertile) eggs if any were removed at candling. These are the "nothing is happening" controls.

**What the farmer writes down (paper sheet, then typed in)**
- Date and time eggs were set; number of eggs; incubator make; temperature and humidity readings.
- At normal check times only (no extra openings): time of the **first crack** seen on any egg, time of the **first duckling out**, and how many hatched in total.
- Anything unusual: power cut, door opened, generator noise.

**How we judge it**
- Train on some hatches and test on a hatch the detector has never heard.
- Report: how many hours of warning it gave before the first crack, and how many false "Starting" messages per day.
- It passes if the warning comes at least about 12 hours ahead in most test hatches, with at most about one false alarm per day. We can change these numbers once real data shows what is realistic.

## Open questions for Hicham

- Is there a farm or person with Muscovy eggs in an incubator we can record from, and when is the next setting?
- What incubator do they use (small homemade box, or a bigger cabinet)?
- Phone first, or go straight to the Raspberry Pi kit?
