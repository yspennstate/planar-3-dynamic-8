# Planar graphs are 3-dynamically 8-colourable

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25086931.svg)](https://doi.org/10.5281/zenodo.25086931)

A proper vertex colouring is 3-dynamic if every vertex of degree d sees at least min{3, d} distinct colours on its neighbourhood. This paper proves that every finite simple planar graph has a 3-dynamic colouring with at most eight colours. This is the case r = 3 of a conjecture of Song, Fan, Chen, Sun and Lai, and improves the previous bound of nine due to Wei and Chen. Since a planar graph needing seven colours is known, the largest 3-dynamic chromatic number of a planar graph is either seven or eight. The proof takes a maximum cut and applies the Four Colour Theorem to two auxiliary planar graphs, one on each side of the cut.

## Files

- [planar-3-dynamic-8.pdf](planar-3-dynamic-8.pdf): the paper
- planar-3-dynamic-8.tex: its source
- verify_cut_colouring.py: the computer check described in the paper (Python 3, NetworkX). Run python verify_cut_colouring.py; it prints the counts given in the paper and exits 0 when every case passes.

Author: Yitzchak Shmalo, The Hebrew University of Jerusalem.

Archived on Zenodo: https://doi.org/10.5281/zenodo.25086931

Current version on Zenodo: https://doi.org/10.5281/zenodo.25159873
