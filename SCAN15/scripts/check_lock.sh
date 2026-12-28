#!/bin/bash
# Read-only: are the Scan 15 commits still the live ones?
export GIT_TERMINAL_PROMPT=0; while read r c; do n=$(git -c credential.helper= ls-remote https://github.com/cainstudio/$r refs/heads/main | cut -f1); [ "$n" = "$c" ] && echo "ok     $r" || echo "MOVED  $r $c -> $n"; done <<L
cain-42-scan15-public-evidence 85e35c89aa852e34319bc88c88d7cbddac896732
cain42-rsi-portal 8118a1f08c375df468f7c35a32ab6393f1d79693
cain-42-public-evidence 00988f88d85aba63541833ae0324a45a7c460946
cain42-proofloop 4d5894afa6ebe0c8391d5ef380d918276475aaae
cain42-governed-memory 3ad9af7e4af0a351e771fd6a61947e2c6382d556
cain42-quorum-audit e4516bc6e0e3b53f310edea2ffbc4ee8c6ce46e6
cain42-falsework 5dd7cfe94660905fe8cf2579abcda8ce1c88a511
cain42-flight-recorder 1d66ebb8fd4b3c9210ba7eff8f8a3a6ae7cbb027
cain42-governance-attack-suite ba587dbcbe5b7348ec25bbe45b819a15b7f2f99a
cain-42-agi-rsi-portal 6abdf3ea67a1119d538a3896b493ed2e8f66eac0
cain-42-external-review-ledger 57bc42d123797b3159241f33b2ed38482dcf3a8b
cain-42-changelogs 1faa2e1da148fcb6e71b440552e152ab22f0b19b
cain-42-huggingface-space 8e6791538226624520d5692f82d774c95e7c3888
cain-studio-lab 8cca324fc7df3e65d716dfac9cbe4448a4393f6d
cainstudio beb6eb2d7b679d1182d86420b243958917698628
L
