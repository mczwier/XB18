# XYZ files for the XB18 and XB51 datasets

This repository contains individual `xyz` files for the XB18 and XB51 datasets
as given in "Halogen Bonds: Benchmarks and Theoretical Analysis" (2013) by
Kozuch and Martin [(doi:10.1021/ct301064t)](https://doi.org/10.1021/ct301064t).

The geometries are taken from the paper's SI and exported in text format from
Excel. The provided Python script (`split-geoms.py`) separates these text files
into individual `xyz` files, and probably depends in minor details on the
exact platform (Mac) and version of Excel I used to open the SI-provided Excel
file.
