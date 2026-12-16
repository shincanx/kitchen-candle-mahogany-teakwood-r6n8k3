import os

ENTRY = """Mahogany Teakwood, inspired-by — my original blend from the public notes only.
One 240 ml jar (7.5 cm across): 160 g coconut-soy wax flakes; 16 g fragrance oil, a 10% load on the wax weight — rich mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g; one 15 cm CD-10 pre-tabbed cotton wick (about 1 g). That is 176 g of pour, about 1 cm below the rim; weigh everything and use a thermometer.
1. Glue-dot the wick dead centre. Warm the clean jar under hot tap water, then dry it.
2. Melt the wax in a heatproof jug over simmering water to 78°C; keep it clear, never smoking.
3. Off the heat at 72°C, add the fragrance and stir slowly for 2 minutes: woods first, lavender as a cool edge, never soapy.
4. At 60°C, pour slowly down the jug's side. Centre the wick with a chopstick, leave undisturbed 24 hours, lid on, and cure 10 days before lighting.
Safety: trim the wick to 5 mm before every burn, burn at most 4 hours on a heatproof surface, and never leave it unattended."""


def main() -> None:
    out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
