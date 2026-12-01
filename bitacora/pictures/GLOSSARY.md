# Pictures — Glossary

_The project's canonical language. Edited in place as terms settle (see `references/glossary-conventions.md`).
One entry per project-specific concept: what it **is** in one or two sentences, the aliases to avoid, and a
`D-NNN` link only for a consequential choice. No implementation detail, no general programming terms._

## Purpose
Balloon decoration design for Sempertex: the words the owner, the curator, the Taller and the agents share.

## Language

<!-- Entry format:
**Order**:
A request from a customer to buy one or more products, from placement to fulfilment.
_Avoid_: Purchase, transaction
_Decision_: D-012 (only when the choice was consequential)
-->
**Tie unit** (unidad de amarre):
A group of balloons tied together as one piece of assembly: single (1), duo (2), trio (3), quartet (4) or quintet (5).
It has one balloon reference. Counting and labelling are done per tie unit, never per balloon.
_Avoid_: cluster (ambiguous), racimo (when the size is meant)

**Body** (cuerpo):
The classic structure an organic piece is built on: quartet or quintet rings along the piece's path, possibly with
alternating sizes or inflation. Counted as rings × balloons per ring, including rings covered by additions.
_Avoid_: base (when a person is reading)

**Organic addition** (adición orgánica):
A tie unit tied on top of the body after it is built, of any reference, to give the organic look. Counted per unit.
_Avoid_: filler balloon (it can be any size), loose balloon (a single is only one kind of addition)

**Balloon reference**:
The Sempertex latex size: R5, R9, R12, R18, R24, R36. No other sizes exist for counting (no R6, no R40).

## Resolved ambiguities

- "organic" was used as if it had no countable unit; resolved: an organic piece = **Body** + **Organic additions**, both counted per **Tie unit** (REQ-037).

<!-- One line each: the loose usage and what it was replaced by.
- "account" was used for both the Customer and the User; resolved: **Customer** is who pays, **User** who signs in. -->

**Decoration**:
A complete thing a person can place in the Taller, with its own recipe and vector. It may be made of several pieces.
_Avoid_: item, element (when a person is reading)
_Decision_: D-095

**Piece** (part of a decoration):
A section cut out of a decoration, such as the lead of a pencil column, marked by `parent_item_id`. It is never listed, searched, embedded or offered by an agent on its own; placing the decoration brings all its pieces.
_Avoid_: part item, sub-item, decoration
_Decision_: D-095
