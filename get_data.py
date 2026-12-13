"""Download the public HDX files this project uses into ./data/raw/ (run once)."""
from pathlib import Path
import urllib.request

HDX = "https://data.humdata.org/dataset"
FILES = {
    "dhs-quickstats_subnational_nga.csv": f"{HDX}/6de94d23-f178-458d-ad0b-69a75d9e0b00/resource/e9862feb-121a-4800-a9c1-80ee42a65bfa/download/dhs-quickstats_subnational_nga.csv",
}

def main():
    out = Path(__file__).resolve().parent / "data" / "raw"
    out.mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        dest = out / name
        if dest.exists():
            print("skip", name); continue
        print("get ", name)
        req = urllib.request.Request(url, headers={"User-Agent": "portfolio-data-projects/1.0"})
        with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
            f.write(r.read())
    print("done")

if __name__ == "__main__":
    main()
