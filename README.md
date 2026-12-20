[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-2ed9c040](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/AARenor/mf_u_bryanphan_one_packet_one_gen_4_1007/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/AARenor/mf_u_bryanphan_one_packet_one_gen_4_1007/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)

# Instant-noodle upgrade

A short Python program that writes one sentence about the single best way to turn a packet of instant noodles into a restaurant-grade bowl.

## Run

Needs Python 3.13 and the standard library only. From this directory:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The script creates the folder named by `MAKEFUN_OUTPUT_DIR` when that variable is set. If that variable is unset, it uses `OUTPUT_DIR`, and `/output` when neither is set. It prints the character count on standard error.

## Output

`out/entry.txt` holds the sentence as UTF-8. The file stops on the last character: there is no trailing newline and no extra blank line. Before writing, the program asserts the text is between 1 and 280 characters.
