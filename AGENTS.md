# AGENTS.md — Codex 등 다른 AI 도구용 안내

이 저장소의 작업 규칙은 **`CLAUDE.md` 에 모두 있다. 작업을 시작하기 전에 `CLAUDE.md` 를 끝까지 읽고 그대로 따른다.**
(Codex 도 Claude 와 같은 규칙을 지킨다. 아래는 그중 가장 중요한 것만 줄인 것이다.)

- 교안은 브라우저로 편집기를 클릭하지 말고 **파일을 직접 고친다**: `taestep/decks/<이름>.json`, 그림은 `taestep/media/` + `taestep/media/index.json`.
- 작업 전 `git pull`(최신 main). 웹 편집기에서도 저장되므로 오래된 파일을 고치면 덮어쓴다.
- 내가 바꾼 파일만 `git add`(`git add -A` 금지) → 커밋 → `git pull` → `git push`(main). PR 은 만들지 않는다.
- 그림을 바꿀 때 같은 파일 이름으로 덮어쓰지 않는다(`…-b.jpg` 처럼 새 이름).
- 교안 · 화면 슬라이드 스킬 규칙: `.claude/skills/taestep/SKILL.md`. 그림: `.claude/skills/codex-image/SKILL.md`.
- 숫자 · 법령 · 날짜를 지어내지 않는다. 확인 못 한 것은 notes 에 '확인 필요'.
- 심폐소생술 · 드론 교안은 고치기 전에 사용자에게 먼저 묻는다(CLAUDE.md 해당 절).
- 암호화된 교안(`"enc": 1`) · `taestep/admin.json` · `taestep/drone/qa/` · `taestep/doc/` 는 읽거나 고치지 않는다.
- 끝나면 GitHub Actions 「Deploy to GitHub Pages」 성공을 확인하고, 무엇을 바꿨는지 사용자에게 알린다.
