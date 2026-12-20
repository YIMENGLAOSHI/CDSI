#!/usr/bin/env bash
# Render each DOCX to PDF, then page-by-page PNG, and check the seven sections.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p /tmp/paper_render
fail=0
for f in docx/*.docx; do
  base=$(basename "$f" .docx)
  rm -rf "/tmp/paper_render/$base"; mkdir -p "/tmp/paper_render/$base"
  libreoffice --headless --convert-to pdf --outdir "/tmp/paper_render/$base" "$f" >/dev/null 2>&1
  pdf="/tmp/paper_render/$base/$base.pdf"
  if [ ! -f "$pdf" ]; then echo "FAIL pdf $base"; fail=1; continue; fi
  pages=$(pdfinfo "$pdf" | awk '/^Pages:/ {print $2}')
  pdftoppm -r 80 -png "$pdf" "/tmp/paper_render/$base/page" >/dev/null 2>&1
  text=$(pdftotext "$pdf" -)
  miss=""
  for sec in "对象定义" "已有结果与卡点" "猜想陈述" "可证伪判据" "需要补的量" "被推翻意味着什么" "限制与不适用范围"; do
    echo "$text" | grep -q "$sec" || miss="$miss $sec"
  done
  blanks=$(python3 - "$base" <<'PY'
import sys, glob
from PIL import Image
base=sys.argv[1]; bad=0
for p in glob.glob(f"/tmp/paper_render/{base}/page-*.png"):
    im=Image.open(p).convert("L")
    if im.getextrema()[1]-im.getextrema()[0] < 10:
        bad+=1
print(bad)
PY
)
  if [ -n "$miss" ] || [ "$blanks" != "0" ]; then
    echo "FAIL $base pages=$pages missing:$miss blank_pages=$blanks"; fail=1
  else
    echo "OK $base pages=$pages all_sections=yes blank_pages=0"
  fi
done
exit $fail
