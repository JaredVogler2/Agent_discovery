# Precommitment to the blind challenge

Before seeing development or holdout results the lead generated an integer with Python secrets.randbits(63). SHA-256 of its ASCII decimal representation, without a newline, is

    226eee9361373994d0de592d889aa86688cc06de98d92d3ecd383abbe42d0a13

The seed and challenge key will be disclosed after predictions are committed. The investigator and lead share an environment, so blinding is procedural. The investigator receives only shuffled cases for scoring and must avoid cross-row linkage as specified in the [protocol](protocol.md).
