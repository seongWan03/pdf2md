# pdf2md

PDF 파일을 Markdown으로 변환하는 AI 에이전트 스킬. [Agent Skills](https://agentskills.io) 표준(`SKILL.md`)을 따르므로 Claude Code, Codex, Gemini CLI, Cursor, GitHub Copilot, OpenCode 등 스킬을 지원하는 대부분의 도구에 설치할 수 있다.

변환은 [`pymupdf4llm`](https://pypi.org/project/pymupdf4llm/)으로 한다 (제목, 목록, 표, 이미지 추출 지원, OCR 미지원).

## 설치

### 아무 에이전트 (skills CLI)

```bash
npx skills add seongWan03/pdf2md
```

설치할 에이전트를 묻는다. 저장소가 private이므로 GitHub 인증(`gh auth login`)이 되어 있어야 한다.

### Claude Code (플러그인)

```
/plugin marketplace add seongWan03/pdf2md
/plugin install pdf2md@pdf2md
```

### 수동 설치

`skills/pdf2md` 폴더를 에이전트의 스킬 디렉터리에 복사한다.

| 도구 | 경로 |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Gemini CLI | `~/.gemini/skills/` |

```bash
git clone https://github.com/seongWan03/pdf2md
cp -r pdf2md/skills/pdf2md ~/.claude/skills/
```

## 직접 실행 (Windows / Linux)

저장소를 clone한 뒤 루트의 `pdf2md.bat`(Windows) 또는 `pdf2md.sh`(Linux/macOS)를 실행한다.

```
pdf2md -F|--file <PDF 파일> [-L|--locate <md 저장 폴더>] [--images]
```

- `-L`을 생략하면 PDF와 같은 폴더에 `<이름>.md`로 저장한다. 폴더가 없으면 만든다.
- `--images`는 이미지를 `<저장 폴더>/<이름>_images/`에 추출한다.

```bat
pdf2md.bat -F report.pdf -L C:\docs\md
```

```bash
./pdf2md.sh --file report.pdf --locate ~/docs/md
```

[uv](https://docs.astral.sh/uv/)가 설치되어 있으면 의존성이 자동 설치된다. uv가 없으면 Python 3.10+와 `pip install pymupdf4llm`이 필요하다. 어디서나 부르려면 저장소 폴더를 `PATH`에 추가한다 (Windows는 `pdf2md`, Linux는 `pdf2md.sh`).
