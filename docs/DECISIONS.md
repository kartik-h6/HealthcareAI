# Design decisions

Short records of choices that are easy to reverse later by accident.

## 001 — Escalate instead of diagnose

A symptom-to-disease predictor cannot be made safe by adding a disclaimer, because the
output itself is the harm: a label invites a person to act on it. A triage tier is the
narrowest useful output, and it is the one a pharmacist is qualified to reason about.

Consequence: `TriageResponse` has no diagnosis field, and a fired red flag suppresses
candidate conditions entirely.

## 002 — 25 conditions, not 100

Breadth is what makes a student project look like a dataset. Depth is what makes it look
like a product. A condition is either fully sourced and reviewed or it is not published.

Consequence: the shipped content set is empty. That is the honest state, not a gap.

## 003 — Rules are data

Red-flag thresholds live in `content/conditions/*.yml` with a `protocol_ref` each, not in
Python. Changing a threshold is a content review with a citation, not a code change.

## 004 — No classifier

The retrieval score is a harmonic mean of condition coverage and input coverage, and both
components are shown to the user. It is explainable line by line. An unexplainable score
is unusable in a clinical conversation, however accurate it claims to be.

## 005 — Citation as an invariant

The validator runs in CI. A published claim without a resolvable, non-placeholder source
fails the build. Stated as policy it is a promise; enforced in CI it is a property.

## 006 — No dose, ever

The validator rejects dose-like text in patient-facing content. This is a hard line: the
project does not give dosing information in any form, including in examples and tests
outside fixtures.

## 007 — Internal deployment only

`deployment_scope` defaults to `internal`. A departmental teaching tool carries little
regulatory weight; the same code on a public URL giving advice to patients does not. The
default is a reminder, not a control — do not deploy this publicly as clinical software.
