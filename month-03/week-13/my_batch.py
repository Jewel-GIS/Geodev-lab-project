"""
Clip every spatial layer in a folder to a study area boundary.
Run from the root of your repository:
    uv run month-03/week-13/batch_clip.py
"""

import logging
import time
from pathlib import Path

import geopandas as gpd
import pandas as pd

INPUT_FOLDER = Path("GeoDev-lab-project-month1-backup/Data/Raw/lga_layers")
BOUNDARY_FILE = Path("GeoDev-lab-project-month1-backup/Data/Processed/Bashorun_ward_boundary.gpkg")
OUTPUT_FOLDER = Path("data/processed/clipped_layers")
SUMMARY_FILE = Path("month-03/week-13/clip_summary.csv")
LOG_FILE = Path("month-03/week-13/clip_run.log")
WORKING_CRS = "EPSG:32631"
OVERWRITE = False

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler(LOG_FILE),logging.StreamHandler()],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)

def load_study_area():
    boundary = gpd.read_file(BOUNDARY_FILE)
    if boundary.empty:
        raise ValueError("Study area boundary is empty")
    if boundary.crs is None:
        raise ValueError("Study area boundary has no CRS")
    boundary = boundary.to_crs(WORKING_CRS)
    return boundary

def clip_layer(layer_path, boundary):
    layer = gpd.read_file(layer_path)
    if layer.empty:
        raise ValueError("Input layer is empty")
    if layer.crs is None:
        raise ValueError("Input layer has no CRS")
    layer = layer.to_crs(WORKING_CRS)
    overlap = layer.geometry.intersects(boundary.geometry.union_all())
    if not overlap.any():
        raise ValueError(f"{layer_path.name} does not overlap the study area boundary")
    clipped = gpd.clip(layer, boundary)
    if clipped.empty:
        raise ValueError(f"{layer_path.name} produced no features after clipping")
    return clipped

def process_one(layer_path, boundary):
    out_path = OUTPUT_FOLDER / f"{layer_path.stem}.gpkg"
    if out_path.exists() and not OVERWRITE:
        logging.info("Skipping %s, output already exists", layer_path.name)
        return {
            "file": layer_path.name,
            "status": "skipped",
            "input_features": None,
            "output_features": None
        }
    layer = gpd.read_file(layer_path)
    input_count = len(layer)
    clipped = clip_layer(layer_path, boundary)

    clipped.to_file(out_path, layer="clipped", driver="GPKG")
    output_count = len(clipped)
    logging.info("Clipped %s: %d -> %d features", layer_path.name, input_count, output_count)
    return {
        "file": layer_path.name, "status": "done", "input_features": input_count, "output_features": output_count}

def main():
    start = time.perf_counter()
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    boundary = load_study_area()
    results = []
    for layer_path in sorted(INPUT_FOLDER.glob("*.gpkg")):
        try:
            results.append(process_one(layer_path, boundary))
        except Exception as error:
            logging.error("Failed on %s: %s", layer_path.name, error)
            results.append({"file": layer_path.name, "status": "failed", "input_features": None, "output_features": None})

    summary = pd.DataFrame(results)
    summary["input_features"] = summary["input_features"].astype("Int64")
    summary["output_features"] = summary["output_features"].astype("Int64")
    summary.to_csv(SUMMARY_FILE, index=False)
    elapsed = time.perf_counter() - start
    logging.info("Finished %d files in %.1f seconds", len(results), elapsed)
    print(summary)


if __name__ == "__main__":
    main()