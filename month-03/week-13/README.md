# Week 13: CRS Checks and Spatial Operations

## What this folder contains
- batch_convert.py: converts every facility CSV in a folder into a GeoPackage of points
- paths_demo.py: using pathlib to read throug a directory/folder
- batch_run.log: This log keeps the full history of every run
- batch_summary.csv: records the status of each file after each run
- my_batch.py: clips every spatial layer in a folder to a study area boundary
- clip_run.log: logs every run from my_batch.py
- clip_summary.csv: records the status of each file from my_batch.py after each run


## How to run it
From the repository root:
uv run month-03/week-13/

## What I found
Having a batch script run through files helps reduce work time

## What went wrong and how I fixed it
While running my_batch.py, a file "settlements_outside_study_area.gpkg" failed cause it did not have any spatial intersection with the study area boundary