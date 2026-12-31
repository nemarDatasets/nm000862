[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000862-blue)](https://doi.org/10.82901/nemar.nm000862)

# Emotion Experiment_fNIRS and EEG data Preprocessing

This BIDS release contains the paired EEG and fNIRS subset of a passive image-viewing study. Only 1 participant among the 51 EEG participants has both modalities in the source release. The 50 EEG-only participants, FieldTrip analysis files, cap file and original project files are omitted. The source includes MATLAB preprocessing scripts. This conversion uses the continuous EEGLAB and OxySoft inputs, without applying those analysis scripts.

## Source

strempfel, teja. Emotion Experiment_fNIRS and EEG data Preprocessing. figshare, version 1.
https://figshare.com/articles/dataset/Emotion_Experiment_fNIRS_and_EEG_data_Preprocessing/30455372/1
https://doi.org/10.6084/m9.figshare.30455372.v1

This release uses CC-BY-4.0. See LICENSE for the terms.

## Recordings

There are 2 recordings and no session directories. The label `task-emotion` indicates passive viewing of emotional and neutral images. The fNIRS run number follows the source file suffix.

* EEG contains 32 channels at 500 Hz in BrainVision format (2,587.112 seconds). The acquisition system was a g.tec g.Nautilus RESEARCH with A2 as reference and AFz as ground. The study reports acquisition filters of 0.1 Hz high-pass and 48–52 Hz notch. BrainVision is the export format.
* fNIRS contains 16 continuous-wave amplitude channels at 50 Hz in SNIRF format (1,559 samples, 31.18 seconds). The Artinis OctaMon+ recorded two wavelengths per measurement pair. Optode coordinates are unavailable. The short segment has no event markers or verified offset relative to the EEG.

The EEG events table contains 300 stimuli, 75 per condition. Strah means fear, Nevtralno neutral, Gnus disgust and Veselje joy. Do not transfer their onsets to the fNIRS segment. The NeuralReport derivative covers EEG metadata and timing.

## Files

* `sub-932/eeg/`: one BrainVision recording (`.vhdr`, `.vmrk`, `.eeg`) with its sidecar, channels table and events table.
* `sub-932/nirs/`: one SNIRF recording with its sidecar, channels table, optodes table and coordinate system file.
* `code/`: conversion scripts and the review records of earlier versions.
* `derivatives/neuralreport/`: the EEG quality report.

## Ethics

Teja Štrempfel's [2024 thesis](https://repozitorij.uni-lj.si/IzpisGradiva.php?id=160739), section 3.1, states:

> Komisija za etiko Pedagoške fakultete Univerze v Ljubljani (KEPeF) je 12.4.2023 potrdila etično ustreznost raziskave.

Sections 3.2.2 and 3.2.3 describe the equipment and acquisition rates, which match the deposited rates. The study recruited 51 people and reported analyses on 50. The paired subset here cannot reproduce the group analysis.
