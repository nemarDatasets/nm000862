"""nm000862 / figshare_30455372 (emotion experiment, fNIRS and EEG preprocessing release): the release holds EEGLAB EEG
(Subject_<code>_eeg.set, MATLAB 7.3) for 51 participants but fNIRS (932_3.oxy4) for one participant only; the deposit holds that
participant as sub-932 (task 'unknown', run 3). Per the coordinator (8 Nov): add the EEG of the fNIRS participant only
(Subject_932_eeg.set -> sub-932); the other 50 EEG-only participants are extra subjects, not a missing modality, and are listed
as skipped (NOT_ADDED.tsv). The EEG covers the whole experiment, so it gets the deposit's task label 'unknown' and no run label
(nothing in the release ties it to the fNIRS file's run 3). Written as BrainVision (32-bit float, microvolts) because the
MATLAB 7.3 .set cannot be copied by mne-bids; channel positions of the .set (EEGLAB template locations) are not written.
"""
from __future__ import annotations

import os
import re
import sys

from .common import eeg_item, line_noise, summarise, units_sentence, write_deposit_report

RX = re.compile(r'^Subject_(\d+)_eeg\.set$')
LABELS = {'Strah': 'fear', 'Nevtralno': 'neutral', 'Gnus': 'disgust', 'Veselje': 'joy'}


def convert(ctx):
    sys.path.insert(0, './work_dir')   # pymatreader (MATLAB 7.3 .set), installed by bin/convert_one.sh
    import mne
    mne.set_log_level('ERROR')
    files = sorted(f for f in os.listdir(ctx.release) if RX.match(f))
    ctx.report['source_files'] = len(files)
    lf_all = None
    for f in files:
        code = RX.match(f).group(1)
        sub = ctx.submap.get(code)
        if sub is None:
            ctx.report['skipped'].append({'source': f, 'reason': 'EEG-only participant: no fNIRS recording in the release or '
                                          'the deposit (coordinator 8 Nov: extra subjects are not a missing modality)'})
            continue
        raw = mne.io.read_raw_eeglab(os.path.join(ctx.release, f), preload=True, verbose=False)
        raw.set_montage(None)
        raw.set_meas_date(None)
        lf, _ = line_noise(raw)
        lf_all = lf
        nirs = [r for r in ctx.runs if r['sub'] == sub]
        eeg_item(ctx, raw, sub, nirs[0]['task'] if nirs else 'unknown', ses=nirs[0]['ses'] if nirs else None, run=None,
                 source=f, fmt='BrainVision', nirs_required=False,
                 nirs_run=(sub, nirs[0]['ses'], nirs[0]['run'], nirs[0]['task']) if nirs else None,
                 sidecar={'PowerLineFrequency': lf if lf else 'n/a', 'EEGReference': 'n/a'})
    s = summarise(ctx)
    ctx.report['summary'] = s
    ctx.report['line_noise_decision'] = {'value': lf_all}
    write_deposit_report(ctx, 'EEG', {'event_labels': LABELS})
    item = ctx.report['items'][0]
    nskip = len(ctx.report['skipped'])
    section = f"""## EEG (added to this copy)

- The release holds EEGLAB EEG for 51 participants but fNIRS for one participant only (sub-932 in this copy). The EEG of that participant (Subject_932_eeg.set) was added as sub-932/eeg/sub-932_task-unknown_eeg.vhdr; it covers the whole experiment ({s['hours']} h, {', '.join(str(x) for x in s['sfreqs'])} Hz) and has the task label of the fNIRS file ('unknown') but no run label, because nothing in the release ties it to the fNIRS file's run 3. The fNIRS file has no events, so no sync could be checked.
- Not added: the EEG of the {nskip} other participants (no fNIRS recording exists for them) and the FieldTrip event files; they stay in the source release.
- The .set file is MATLAB 7.3 and was written as BrainVision (32-bit float, microvolts): {item['source_stats']['types']} channels, names as in the release; the read-back equals the source data within float32 precision. The EEGLAB channel locations (template positions) and the release's Chanlocs_EEG_fNIRS_cap_setup.sfp are not added.
- {units_sentence(s, 'the EEGLAB file (EEGLAB stores microvolts)')}
- Events: the {item['n_events']} EEGLAB events of the file (trial_type as in the release: Strah, Nevtralno, Gnus, Veselje; Slovenian for fear, neutral, disgust, joy).
- PowerLineFrequency: {lf_all if lf_all else 'n/a'} (from the EEG spectrum); EEGReference: not stated in the release (n/a).
"""
    replace = [('- Not converted: EEG (.set), FieldTrip event .mat files, MATLAB preprocessing scripts.',
                "- Not converted: the EEG (.set) of the 50 participants without fNIRS, FieldTrip event .mat files, MATLAB "
                "preprocessing scripts. The EEG of the fNIRS participant is included (section 'EEG (added to this copy)').")]
    changes = ("- Added EEG: the EEGLAB recording of the fNIRS participant (sub-932, whole experiment) under sub-932/eeg/ as "
               "BrainVision, events from the EEGLAB events; the 50 EEG-only participants of the release are not added; "
               "code/modalities/ (converter and report); README section 'EEG (added to this copy)'; dataset_description "
               "GeneratedBy entry for the conversion.")
    return {'modalities': ['EEG'], 'readme_section': section, 'readme_replace': replace, 'changes': changes,
            'proposed_name': None}   # the deposit name already says fNIRS and EEG
