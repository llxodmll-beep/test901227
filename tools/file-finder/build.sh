#!/bin/sh
# 빠른 파일 찾기 — 윈도우용 실행 파일 만들기 (리눅스의 mono 로 .NET Framework 4 용 exe 를 만든다)
# 결과: install/QuickFind.exe  (윈도우 10 · 11 에 기본으로 들어 있는 .NET Framework 4.8 로 실행)
set -e
cd "$(dirname "$0")"
OUT=../../install/QuickFind.exe
mcs -nologo -target:winexe -platform:anycpu -optimize+ -sdk:4.5 \
  -win32icon:src/app.ico -resource:src/logo.png,logo.png -win32manifest:src/app.manifest \
  -r:System.IO.Compression.dll -r:System.IO.Compression.FileSystem.dll -r:System.Windows.Forms.dll -r:System.Drawing.dll -r:System.Core.dll \
  -out:"$OUT" src/*.cs
ls -l "$OUT"
