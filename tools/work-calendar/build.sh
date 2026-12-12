#!/bin/sh
# 업무 달력(TAE PLAN) — 윈도우용 실행 파일 만들기 (리눅스의 mono 로 .NET Framework 4 용 exe)
# 결과: install/TaePlan.exe  (윈도우 10 · 11 의 .NET Framework 4.8 로 실행)
set -e
cd "$(dirname "$0")"
OUT=../../install/TaePlan.exe
mcs -nologo -target:winexe -platform:anycpu -optimize+ -sdk:4.5 \
  -win32icon:src/app.ico -win32manifest:src/app.manifest \
  -resource:src/logo.png,logo.png -resource:gas/Code.gs,Code.gs \
  -r:System.Windows.Forms.dll -r:System.Drawing.dll -r:System.Core.dll -r:System.Web.Extensions.dll \
  -out:"$OUT" src/*.cs
ls -l "$OUT"
