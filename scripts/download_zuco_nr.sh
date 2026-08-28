#!/bin/bash
# Download all ZuCo 2.0 NR task .mat files
# Run with: bash download_zuco_nr.sh &

OUT="${DATA_ROOT:-$(cd "$(dirname "$0")/.." && pwd)/data}/raw/zuco_raw/NR"
mkdir -p "$OUT"
BASE="https://files.de-1.osf.io/v1/resources/2urht/providers/osfstorage"

declare -A FILES
FILES[resultsYDR_NR.mat]="5dd7f10f6fc7690009d4d85c"
FILES[resultsYFR_NR.mat]="5dd7f163ab905e0009e29f30"
FILES[resultsYFS_NR.mat]="5dd7f14bfbde36000c8f59c3"
FILES[resultsYAC_NR.mat]="5dd7ee02fbde36000c8f5645"
FILES[resultsYDG_NR.mat]="5dd7f151ab905e000be2b419"
FILES[resultsYHS_NR.mat]="5dd7d4a4ab905e000ae2a42b"
FILES[resultsYMD_NR.mat]="5dd7d722ab905e000ae2a723"
FILES[resultsYLS_NR.mat]="5dd7d6276fc769000cd4d6d2"
FILES[resultsYRH_NR.mat]="5dd7d9df215a8f000c4d2e56"
FILES[resultsYRK_NR.mat]="5dd7dc78215a8f00094cf8e2"
FILES[resultsYSD_NR.mat]="5dd7dc3cab905e000be29c96"
FILES[resultsYRP_NR.mat]="5dd7dd14fbde36000b8f32bd"
FILES[resultsYSL_NR.mat]="5dd7df016fc769000cd4df63"
FILES[resultsYTL_NR.mat]="5dd7e0cf215a8f000b4d14de"
FILES[resultsYAG_NR.mat]="5dd7efc8fbde36000a8f393a"
FILES[resultsYAK_NR.mat]="5dd7eeecab905e000be2b16d"
FILES[resultsYIS_NR.mat]="5dd7d67dfbde36000c8f3cd0"
FILES[resultsYMS_NR.mat]="5dd7da66215a8f000a4d029f"

for fname in "${!FILES[@]}"; do
    fid="${FILES[$fname]}"
    if [ -f "$OUT/$fname" ] && [ $(stat -c%s "$OUT/$fname") -gt 1000000 ]; then
        echo "SKIP $fname (already exists)"
        continue
    fi
    echo "$(date +%H:%M) Downloading $fname..."
    wget -q -O "$OUT/$fname" "${BASE}/${fid}?action=download"
    echo "$(date +%H:%M) Done $fname ($(du -h "$OUT/$fname" | cut -f1))"
done
echo "ALL DONE"
