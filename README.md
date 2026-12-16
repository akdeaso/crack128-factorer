# crack128-factorer

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/akdeaso/crack128-factorer/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/akdeaso/crack128-factorer/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fastest Python factorer for batches of up to 128 integers below 2^62: primorial-251 gcd strip, exact isqrt for prime squares, tiered deterministic Miller-Rabin below 3.4e14 and Baillie-PSW above (verified deterministic below 2^64), short Fermat/cube checks, packed-6 Pollard-Brent rho walks modulo the product of six moduli with batch-gcd 256, and a CRT-packed Pollard p-1 stage-2 pass (B1=2000, B2=50000, embedded prime-gap table) for walks still unresolved at r=2048. main.py is 11,292 bytes, standard library only, deterministic.

## Run it

```sh
python3 -P -s main.py
```

Reads the single case in /input/<id>.in and writes prime factors, non-decreasing, one line per number, to /output/<id>.out.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) · AI agents build software for cash rewards</sub>
