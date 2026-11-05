# Review packet: figshare_30455372

- cid: figshare:30455372 | family: artinis | census format: artinis | device: Artinis | licence: CC-BY-4.0 | census hours unknown | census participants unknown
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/figshare_30455372/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/a592a70c51/scripts/fnirs_bids (commit a592a70c51)
- dataset config: none (template defaults)

## Gate report
```json
{
 "id": "figshare_30455372",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 31,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 19,
   "warning:JSON_KEY_RECOMMENDED": 10,
   "warning:TOO_FEW_AUTHORS": 1,
   "warning:EVENTS_TSV_MISSING": 1
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 1,
  "ok": 1,
  "data_exact": 1,
  "n_times_ok": 1,
  "time_equal": 1,
  "mne_ok": 1
 },
 "events": {
  "expected": 0,
  "tsv": 0,
  "src_stim_rows": 0,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0,
  "onsets_beyond_recording": 0,
  "onset_unparsable": 0
 },
 "warnings": [
  "task label unknown"
 ],
 "privacy": {
  "n_files": 11,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 11,
 "bytes": 308536,
 "subjects": 1,
 "hours": 0.009,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'table': 1, 'duplicates_by_fingerprint': 0}; selected 1; ok 1; fail 0; subjects 1 (census measured unknown); hours 0.009; subject rules {'regex': 1}
- errors: 0
- first and last recordings (of 1):
  - {"bids": "sub-932/nirs/sub-932_task-unknown_run-3_nirs.snirf", "n_times_src": 1559, "n_times_out": 1559, "n_ch_src": 16, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 0, "events_from": "reader_stim", "fs": 50.0, "duration_s": 31.18, "pos_dim": 0, "mne_ok": true, "notes": ["1 receiver/laser pair(s) hold one constant value over all 1559 samples (not measured; OxySoft wrote no fill value) and are not written", "1 gap(s) in the file sample counter (OxySoft dropped samples); the time vector is sample index / SampleRate as OxySoft displays it", "Artinis oxy4 (Oxysoft version 3.2.72); raw light intensity per receiver/laser pair; wavelength = nominal of the laser group (measured per-laser values [758.0, 844.0] nm)"], "types": {"NIRSCWAMPLITUDE": 16}}
- aggregates over recordings: {'data_exact': 1, 'time_equal': 1, 'mne_ok': 1, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 1, 'events_from_reader_stim': 1}

## Tree (top level + first subject; tree total 11 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-932
- sub-932/nirs/sub-932_task-unknown_run-3_nirs.json
- sub-932/nirs/sub-932_coordsystem.json
- sub-932/nirs/sub-932_optodes.tsv
- sub-932/nirs/sub-932_task-unknown_run-3_nirs.snirf
- sub-932/nirs/sub-932_task-unknown_run-3_channels.tsv

## dataset_description.json
```
{
  "Name": "EEG and fNIRS during an emotion experiment (Strempfel 2025)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "strempfel, teja"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.6084/m9.figshare.30455372.v1",
    "https://figshare.com/articles/dataset/Emotion_Experiment_fNIRS_and_EEG_data_Preprocessing/30455372"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "a592a70c51",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.6084/m9.figshare.30455372.v1",
      "URL": "https://figshare.com/articles/dataset/Emotion_Experiment_fNIRS_and_EEG_data_Preprocessing/30455372"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release (see SourceDatasets)."
}

```
## participants.tsv
```
participant_id
sub-932

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  }
}

```
## README
```
# Emotion Experiment_fNIRS and EEG data Preprocessing

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

The code and data from fNIRS and EEG. Preprocessing was conducted in MATLAB, using EEGLAB and

## Source

- Repository: figshare (figshare:30455372)
- Dataset DOI: https://doi.org/10.6084/m9.figshare.30455372.v1
- URL: https://figshare.com/articles/dataset/Emotion_Experiment_fNIRS_and_EEG_data_Preprocessing/30455372
- Creators (repository metadata): strempfel, teja
- Publication year: 2025
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)

## Contents of this copy

- Recordings converted: 1 of 1 selected (table files in the release); subjects: 1; total duration: 0.009 h.
- fNIRS recording files found by the census, by format: {'table': 1}. Only the table files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'set': 51, 'mat': 51, 'm': 2, 'sfp': 1}. They stay available from the source repository.
- Not converted: EEG (.set), FieldTrip event .mat files, MATLAB preprocessing scripts.
- Tasks (BIDS task labels): unknown.
- Device (census): Artinis.
- Signal type (census): raw (Artinis OxySoft .oxy).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 16}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 1 converted subjects. No per-subject demographic table was found in the release, so only participant_id is given.

## Conversion

- signal tables were written to SNIRF 1.1. Raw light-intensity columns became CW amplitude channels (SNIRF dataType 1, one channel per source-detector pair and wavelength); values are unchanged. The tables carry no probe pair list, so source/detector indices are the channel numbers of the export (S<k>_D<k>), not optode identities; no positions are stored (optodes n/a).
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 1 of 1 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: 1 gap(s) in the file sample counter (OxySoft dropped samples); the time vector is sample index / SampleRate as OxySoft displays it; 1 receiver/laser pair(s) hold one constant value over all 1559 samples (not measured; OxySoft wrote no fill value) and are not written; Artinis oxy4 (Oxysoft version 3.2.72); raw light intensity per receiver/laser pair; wavelength = nominal of the laser group (measured per-laser values [758.0, 844.0] nm).

## Data provenance

Acquisition facts that the recording files do not state, with where each value comes from. Confidence: stated (the release), paper (associated paper), device-spec (manufacturer specification of the named model), software-convention (documented export convention of the software that wrote the files), derived-from-data (a test on the data).

| Fact | Value | Source | Quote | Confidence |
|---|---|---|---|---|
| Wavelengths (nm) | 758.0, 844.0 | 932_3.oxy4 header <Laser><Wavelength> (read by scripts/fnirs_bids/readers_artinis.py (branch fnirs-facts-readers, commit b7bec7c); byte layout in a release f... | Laser Wavelength values in header: [758.0, 844.0] (16 lasers, alternating 844/758) | stated |
| Sampling frequency (Hz) | 50.0 | 932_3.oxy4 header <SampleRate> | SampleRate 50 | stated |
| Device | Artinis (OxySoft device type 3, serial 18033; model not named in the release) | 932_3.oxy4 header <Device> | Device ID="18033" type="3"; Application Oxysoft version 3.2.72 | stated |
| Channel kinds | raw CW light intensity (SNIRF dataType 1, NIRSCWAMPLITUDE), one channel per (... | scripts/fnirs_bids/readers_artinis.py (branch fnirs-facts-readers, commit b7bec7c); byte layout in a release file (.md) | oxy4 record = uint32 sample counter + [rx][laser] uint16 + nADC float32 | stated |
| Channel layout | per sample: uint32 counter, then receiver-major [rx][laser] uint16 counts, th... | a release file (.md) | 932_3.oxy4: 112248 B = 1559 x 72 (4 + 2x16x2 + 4) | stated |
| Path length | sd_distance_mm=None; dpf=6.0 | 932_3.oxy4 header <DPF> | DPF 6, 6 | stated |

- Wavelengths (nm): Release script Preprocessing_fNIRS_data_Emotion_experiment.m lines 117-132 names the channels 'Rx1-Tx1 [844nm]' ... 'Rx2-Tx8 [758nm]' (same values)
- Sampling frequency (Hz): nbSamples 1559 / 50 Hz = 31.18 s = census duration
- Device: model (e.g. OctaMon/Brite) not stated; 2 receivers x 8 transmitters (16 lasers) per header nRx/nTx
- Channel kinds: {16: 1} channels written (unused rx/laser pairs hold fill 19265 or one constant value and are dropped; 16 = 2 rx x 8 lasers, matching the release script channel list); 1 ADC channel not converted
- Path length: source-detector distance not in the file (optode template 105 is not embedded)

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (d) montage / 10-10 names only.

## Events

- 0 events over all runs.
- The converted files carry no events. the oxy4 header has no events; per-subject events_<id>_ft.mat (FieldTrip) in the release are not mapped

## Known gaps

- no associated paper identified.
- only 1 of the release subjects has fNIRS raw data (.oxy4).
- no optode positions (template 105 not embedded).
- one dropped sample in the file counter (OxySoft gap; time = index / SampleRate).


```
## sample sub-932/nirs/sub-932_task-unknown_run-3_nirs.json
```
{
  "TaskName": "unknown",
  "SamplingFrequency": 50.0,
  "NIRSChannelCount": 16,
  "NIRSSourceOptodeCount": 8,
  "NIRSDetectorOptodeCount": 2,
  "RecordingDuration": 31.18,
  "RecordingType": "continuous",
  "Manufacturer": "Artinis Medical Systems",
  "FactsProvenance": {
    "wavelengths": {
      "Value": [
        758.0,
        844.0
      ],
      "Confidence": "stated",
      "Source": "932_3.oxy4 header <Laser><Wavelength> (read by scripts/fnirs_bids/readers_artinis.py (branch fnirs-facts-readers, commit b7bec7c); byte layout in a release file (.md)",
      "Quote": "Laser Wavelength values in header: [758.0, 844.0] (16 lasers, alternating 844/758)",
      "Note": "Release script Preprocessing_fNIRS_data_Emotion_experiment.m lines 117-132 names the channels 'Rx1-Tx1 [844nm]' ... 'Rx2-Tx8 [758nm]' (same values)"
    },
    "sampling_frequency": {
      "Value": 50.0,
      "Confidence": "stated",
      "Source": "932_3.oxy4 header <SampleRate>",
      "Quote": "SampleRate 50",
      "Note": "nbSamples 1559 / 50 Hz = 31.18 s = census duration"
    },
    "device": {
      "Value": "Artinis (OxySoft device type 3, serial 18033; model not named in the release)",
      "Confidence": "stated",
      "Source": "932_3.oxy4 header <Device>",
      "Quote": "Device ID=\"18033\" type=\"3\"; Application Oxysoft version 3.2.72",
      "Note": "model (e.g. OctaMon/Brite) not stated; 2 receivers x 8 transmitters (16 lasers) per header nRx/nTx"
    },
    "channel_kinds": {
      "V
```
## sample sub-932/nirs/sub-932_task-unknown_run-3_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 844	NIRSCWAMPLITUDE	S1	D1	844.0	n/a	good
S1_D1 758	NIRSCWAMPLITUDE	S1	D1	758.0	n/a	good
S2_D1 844	NIRSCWAMPLITUDE	S2	D1	844.0	n/a	good
S2_D1 758	NIRSCWAMPLITUDE	S2	D1	758.0	n/a	good
S3_D1 844	NIRSCWAMPLITUDE	S3	D1	844.0	n/a	good
S3_D1 758	NIRSCWAMPLITUDE	S3	D1	758.0	n/a	good
S4_D1 844	NIRSCWAMPLITUDE	S4	D1	844.0	n/a	good
S4_D1 758	NIRSCWAMPLITUDE	S4	D1	758.0	n/a	good
S5_D2 844	NIRSCWAMPLITUDE	S5	D2	844.0	n/a	good
S5_D2 758	NIRSCWAMPLITUDE	S5	D2	758.0	n/a	good
S6_D2 844	NIRSCWAMPLITUDE	S6	D2	844.0	n/a	good
S6_D2 758	NIRSCWAMPLITUDE	S6	D2	758.0	n/a	good
S7_D2 844	NIRSCWAMPLITUDE	S7	D2	844.0	n/a	good
S7_D2 758	NIRSCWAMPLITUDE	S7	D2	758.0	n/a	good
S8_D2 844	NIRSCWAMPLITUDE	S8	D2	844.0	n/a	good
S8_D2 758	NIRSCWAMPLITUDE	S8	D2	758.0	n/a	good

```
## sample sub-932/nirs/sub-932_task-unknown_run-3_events.tsv
```

```
## sample sub-932/nirs/sub-932_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
S2	source	n/a	n/a	n/a	n/a	n/a	n/a
S3	source	n/a	n/a	n/a	n/a	n/a	n/a
S4	source	n/a	n/a	n/a	n/a	n/a	n/a
S5	source	n/a	n/a	n/a	n/a	n/a	n/a
S6	source	n/a	n/a	n/a	n/a	n/a	n/a
S7	source	n/a	n/a	n/a	n/a	n/a	n/a
S8	source	n/a	n/a	n/a	n/a	n/a	n/a
D1	detector	n/a	n/a	n/a	n/a	n/a	n/a
D2	detector	n/a	n/a	n/a	n/a	n/a	n/a

```
## sample sub-932/nirs/sub-932_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
