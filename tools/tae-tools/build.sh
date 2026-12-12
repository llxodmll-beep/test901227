#!/bin/sh
# TAE 업무 도구 — 파일 찾기 · 업무 달력 · 문구 모음 · 결재 전 점검 · 기한 계산을 한 exe 로 (리눅스 mono 로 .NET Framework 4 용 exe)
# 결과: install/TaeTools.exe
set -e
cd "$(dirname "$0")"
OUT=../../install/TaeTools.exe
mcs -nologo -target:winexe -platform:anycpu -optimize+ -sdk:4.5 -main:TaeTools.Program -define:TAETOOLS \
  -win32icon:src/app.ico -win32manifest:../file-finder/src/app.manifest \
  -resource:../file-finder/src/logo.png,logo.png -resource:../work-calendar/gas/Code.gs,Code.gs \
  -resource:src/dock-search.png,dock-search.png -resource:src/dock-cal.png,dock-cal.png \
  -resource:src/dock-snip.png,dock-snip.png -resource:src/dock-check.png,dock-check.png -resource:src/dock-due.png,dock-due.png \
  -r:System.Windows.Forms.dll -r:System.Drawing.dll -r:System.Core.dll -r:System.Web.Extensions.dll -r:System.IO.Compression.dll -r:System.Xml.dll \
  -nowarn:108,1690,169,414,649 \
  -out:"$OUT" src/*.cs ../file-finder/src/*.cs ../work-calendar/src/*.cs
ls -l "$OUT"
