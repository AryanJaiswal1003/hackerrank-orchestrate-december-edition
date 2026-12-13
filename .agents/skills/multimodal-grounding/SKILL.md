---
name: multimodal-grounding
description: Ground creative recommendations in the actual image or video asset and relevant performance evidence. Use when a request mentions visual details, audio, copy, timestamps, openings, or creative eligibility.
---

# Purpose

Prevent file existence or successful decoding from being mistaken for semantic
creative inspection.

## Activation conditions

Use for image/video/audio inspection, creative-dependent eligibility, frame
selection, timestamp claims, or recommendations about what to keep or edit.

## Required inputs

- The real `ads.media_path`, asset hash, modality, and request cutoff.
- Relevant served window or video segment metrics.
- A vision/audio observation and its uncertainty.

## Mandatory procedure

1. Resolve and open the actual media asset.
2. For videos, inspect metadata, relevant segments, served windows, and enough
   timestamped frames to support sequence-wide claims.
3. Record path, hash, timestamps, model response, and uncertainty.
4. Connect observations to placement, audience, and primary/protected metrics.
5. Complete inspection before using creative compliance as booking eligibility.
6. Cache observations only with the inspection context that produced them.

## Prohibited practices

- Claiming semantic inspection from existence, decoding, or one unsupported
  frame.
- Fabricating visual, audio, copy, timestamp, or effectiveness details.
- Treating a CTA description as a click metric.

## Verification commands or evidence requirements

Review `code/traces/` for media path, timestamp, observation, and uncertainty.
Use the doctor/media checks and `python -m pytest code/tests -q`; identify what
was actually inspected.

## Failure handling

Return missing-media or insufficient-observation status and remove any claim
that the unavailable observation would have supported.

## Completion criteria

Every creative claim cites an opened asset and relevant performance evidence;
uncertainty and timestamp bounds are retained.

## Relevant project source files

`code/agent/media.py`, `code/providers/vision.py`, `code/agent/graph.py`,
`code/data_access/archive.py`, and `dataset/media/`.
