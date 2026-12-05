# Geodev-lab-project

## Research Question

Which populated areas of Bashorun Ward, Ibadan North LGA, Oyo State, are poorly served by both transportation infrastructure and health facilities?


## Weekly Work

### Week 1 — Project Brief

The project brief defines the research question, study area, aim, objectives, problem statement, and datasets used for the analysis.

[View Week 1 — Project Brief](Project-brief.md)

### Week 2 — Data Notes

The data notes describe the datasets downloaded for the project, their sources, and their intended use in the analysis.

[View Week 2 — Data Notes](data-notes.md)

### Week 3 — Data Preparation and Quality Checks

This section documents the preparation of the project datasets and the quality checks carried out before analysis.

[View Week 3 — Data Preparation](data-preparation.md)

### Week 4 — (Month 1 Result)

As part of the first month of analysis, a 300-metre buffer was created around health facilities in Bashorun Ward to identify areas located within 300 metres of a health facility.

The analysis produced 300-metre coverage zones around the health facilities.
This result provides an initial assessment of health-facility spatial coverage and forms part of the wider analysis of transportation and health-facility accessibility in Bashorun Ward.

[View the Month 1 Summary](month-1-summary.md)

[View Week 4 — Map Result](Bashorun%20HF%20Analysis1.png)


## Study Area

Bashorun Ward, Ibadan North Local Government Area, Oyo State, Nigeria.


## Tools

- QGIS
- GIS spatial analysis
- Raster analysis
- Vector analysis
- Zonal statistics
- Proximity analysis


## Project Status

**Month 1 — Analysis completed**

The repository contains the project brief, data notes, data preparation and quality checks, analysis results, map output, and monthly summary.

## Month 2: development environment and early Python

- Week 5: set up Python, VS Code and the terminal. hello.py runs.

- Week 6: set up the project with uv and added pandas.
- check.py prints the pandas version.

- Week 7: analyse.py reads wards.csv and converts each area and classifies each ward.

- Week 8: inspect_data.py summarizes depth and yield in my study area settlement data

- Week 9: created summary.py to refactor the Python code in inspect_data.py. The refactored code produces identical results while making the code cleaner and easier to understand.


**Month 2 — Python development and refactoring completed**

The repository contains the Python development setup, project environment, data analysis scripts, settlement data summaries, and refactored code.

## Month 3: Geospatial Python and Auomation

- Week 10: Geopandas. Loaded, checked, joined and mapped my study area in code
- Week 11: Coordinate Reference Systems and Spatial Operations in Python. Reprojected to EPSG:32631
- Week 12: Raster Inspection, NDVI and zonal statistics
- Week 13: Batch processing. my_batch.py processes clipping to my study area for every file in a folder and logs each run