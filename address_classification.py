import re
import pandas as pd

# config
INPUT_PATH  = "" # enter your input csv path
OUTPUT_PATH = "" # enter your csv output path

# Regex for classification
commercial = re.compile(
    r'\b(factory|warehouse|godown|showroom|workshop|industries|industrial)\b',
    re.I
)

gvt_building = re.compile(
    r'\b(police\s*(quarters?|qtrs?|qutars?)|railway\s*(quarters?|qtrs?|colony)|'
    r'govt\s*quarters?|staff\s*quarters?|keb\s*quarters?)\b',
    re.I
)

apartment = re.compile(
    r'\b(appt|apts|apartment|appartment|enclave\s*appts?|silver\s*bell|'
    r'fortune\s*appt|mahaveer|janapriya|ds\s*max)\b',
    re.I
)

residential = re.compile(
    r'\b(layout|nagar|nagara|nilaya|colony|extension|badavane|'
    r'stage|block|cross|main\s*road|hobli|katte|w/o|s/o|d/o|h/o|c/o)\b',
    re.I
)

PG = re.compile(
    r'\b(paying\s*guest|pg\s*hostel|ladies\s*hostel|gents\s*hostel|'
    r'boys\s*hostel|girls\s*hostel|coliving)\b',
    re.I
)

hotel = re.compile(
    r'\b(hotel\s+\w+|\w+\s+hotel|inn\s+\w+|lodge\s+\w+|oyo\s+rooms?)\b',
    re.I
)

prefix = re.compile(
    r'\b(near|nr\.?|opp\.?|behind|bhd|adj|next\s*to|opposite)\s+\S+',
    flags=re.I
)


def classify_address(address: str) -> str:
    addr = str(address or '').strip()

    addr_no_landmark = prefix.sub('', addr)

    if commercial.search(addr_no_landmark):
        return 'Commercial'

    if gvt_building.search(addr):
        return 'Residential - Govt Quarters'

    if PG.search(addr):
        return 'Residential - PG'

    if hotel.search(addr):
        return 'Residential - Hotel'

    if apartment.search(addr):
        return 'Residential - Apartment'

    if residential.search(addr):
        return 'Residential'

    return 'Residential'


def main():
    df = pd.read_csv(INPUT_PATH)
    print(f"Loaded {len(df):,} rows")
    print(f"No. of Columns: {list(df.columns)}")

    for col in ['ConsumerNo', 'Consumer_Address']: # change if your columns are named differently
        if col not in df.columns:
            raise ValueError(f"Column '{col}' not found. Available: {list(df.columns)}")

    df['address_type'] = df['Consumer_Address'].apply(classify_address)

    print(f"\nAddress type distribution ({len(df):,} total):")
    dist = df['address_type'].value_counts()
    for t, c in dist.items():
        print(f"  {t:<35} {c:>5}  ({c/len(df)*100:.1f}%)")

    out = df[['ConsumerNo', 'Consumer_Address', 'address_type']].copy()
    out.to_csv(OUTPUT_PATH, index=False)
    print(f"\n✓ Output written to '{OUTPUT_PATH}'")


if __name__ == '__main__':
    main()