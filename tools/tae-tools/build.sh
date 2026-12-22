#!/bin/sh
# TAE 업무 도구 — 빠른 파일 찾기 + 업무 달력을 한 exe 로 (리눅스 mono 로 .NET Framework 4 용 exe)
# 결과: install/TaeTools.exe
set -e
cd "$(dirname "$0")"
OUT=../../install/TaeTools.exe
mcs -nologo -target:winexe -platform:anycpu -optimize+ -sdk:4.5 -main:TaeTools.Program -define:TAETOOLS \
  -win32icon:src/app.ico -win32manifest:../file-finder/src/app.manifest \
  -resource:../file-finder/src/logo.png,logo.png -resource:../work-calendar/gas/Code.gs,Code.gs \
  -resource:src/dock-search.png,dock-search.png -resource:src/dock-cal.png,dock-cal.png -resource:src/dock-send.png,dock-send.png -resource:src/dock-law.png,dock-law.png -resource:src/rules.tsv,rules.tsv -resource:src/ordins.tsv,ordins.tsv \
  -r:System.Windows.Forms.dll -r:System.Drawing.dll -r:System.Core.dll -r:System.Web.Extensions.dll -r:System.IO.Compression.dll -r:System.IO.Compression.FileSystem.dll \
  -nowarn:108,1690,169,414,649 \
  -out:"$OUT" src/*.cs ../file-finder/src/*.cs ../work-calendar/src/*.cs
ls -l "$OUT"
# 새 판 저절로 받기용: 판 번호 + exe 확인값(SHA-256) — exe 와 함께 커밋한다
V=$(grep -o 'Version = "[0-9.]*"' src/Host.cs | grep -o '[0-9][0-9.]*')
SHA=$(sha256sum "$OUT" | cut -d' ' -f1)
printf '%s\n%s\n' "$V" "$SHA" > ../../install/version.txt
cat ../../install/version.txt
