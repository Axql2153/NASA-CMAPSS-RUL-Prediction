from pathlib import Path
import urllib.request
import zipfile
import pandas as pd

CMAPSS_URL = "https://data.nasa.gov/docs/legacy/CMAPSSData.zip"

COLUMNS = (
    ["unit", "cycle"]
    + [f"op_{i}" for i in range(1, 4)]
    + [f"sensor_{i}" for i in range(1, 22)]
)


def download_cmapss_dataset(
    data_dir: Path | str = "data",
    url: str = CMAPSS_URL,
) -> Path:
    base_dir = Path(data_dir)
    base_dir.mkdir(parents=True, exist_ok=True)
    zip_path = base_dir / "CMAPSSData.zip"

    if not zip_path.exists():
        urllib.request.urlretrieve(url, zip_path)
        print("CMAPSS dataset downloaded")

    if not (base_dir / "train_FD001.txt").exists():
        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            zip_ref.extractall(base_dir)
        print("CMAPSS dataset extracted")

    return base_dir


def load_data(path: Path | str, col_names: list[str] = COLUMNS) -> pd.DataFrame:
    df = pd.read_csv(
        Path(path),
        sep=r"\s+",
        header=None,
        names=col_names,
    ).dropna(axis=1, how="all")
    return df


def load_rul(path: Path | str) -> pd.DataFrame:
    df = pd.read_csv(
        Path(path),
        sep=r"\s+",
        header=None,
        names=["RUL"],
    ).dropna(axis=1, how="all")
    return df