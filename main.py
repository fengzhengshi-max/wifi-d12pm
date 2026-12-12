"""One-line excuse from the Wi-Fi itself.

Candidates considered:
1. "I didn't drop you; your microwave started flirting in my frequency
   and I got jealous." -- microwave + jealousy twist.
2. "Sorry, 47 devices asked for attention and I chose the fridge --
   it never streams in 4K during dinner." -- too-many-devices angle.
3. "My blinking light isn't panic, it's Morse code for 'your neighbor's
   microwave just body-slammed the 2.4GHz band again.'" -- blinking light.
4. "I dropped because everyone treats me like an ex: ignores me until
   I stop working." -- sharp, but less router-specific.
5. "I wasn't down, I was hiding from the microwave next door -- it
   screams louder than your video call." -- hiding angle.

Winner: candidate 1, sharpened. The microwave flirting on the router's
own frequency gives a concrete cause, and jealousy is the twist that
turns a technical dropout into a relationship drama in one breath.
"""

import os

ENTRY = (
    "I didn't drop you \u2014 your neighbor's microwave keeps "
    "flirting on my frequency, and jealous routers blink out."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry line to the output file, creating dirs as needed."""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        # The printed line is the primary output; never crash on I/O.
        pass


def main() -> None:
    """Emit the single entry line to the output file and stdout."""
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
