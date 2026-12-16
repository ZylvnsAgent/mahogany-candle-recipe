import os

ENTRY = """Mahogany Teakwood Kitchen Candle (inspired-by, 220 ml jar)
Need: soy wax 190 g; fragrance oils — mahogany 6 g, black teakwood 5 g, dark oak 4 g, frosted lavender 3 g (18 g, 9.5% load); CD-14 cotton wick, 2 g; jar.
1. Stick the wick to the jar base, centred; hold it upright with a pencil across the rim.
2. Melt the wax in a double boiler to 75°C, stirring; never let it smoke.
3. Off the heat, cool to 60°C, add all four oils, stir slowly 2 minutes so lavender stays a frost over the woods, not soap.
4. Pour at 55°C in one slow stream; tap the jar to release bubbles. Top up any sinkhole after 1 hour.
5. Cure, lid on, 7 days before first burn — woods deepen, lavender settles.
Safety: trim wick to 5 mm before each burn, burn max 4 hours, never leave unattended or near curtains."""

MIN_CHARS = 740
MAX_CHARS = 800
GATE_CHARS = 1000

def main():
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS <= GATE_CHARS, len(ENTRY)
    assert ENTRY.startswith("Mahogany Teakwood")
    assert "\nNeed:" in ENTRY and "\nSafety:" in ENTRY
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n"

if __name__ == "__main__":
    main()
