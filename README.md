[![CI](https://github.com/maksudoliymajlis-alt/claude-studio-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/maksudoliymajlis-alt/claude-studio-skills/actions/workflows/ci.yml)

# claude-studio-skills — Production Agent Skills (`SKILL.md`) for Motion Video, Spatial UI, Legal Compliance & Uzbek NLP

Open-source collection of modular **`SKILL.md` agent skills** and deterministic Python helper scripts built for **Claude Code**, **Google Antigravity**, and **OpenAI Codex**.

## Included Skills

| Skill | Domain | Included Scripts & Capabilities |
| :--- | :--- | :--- |
| [`video-motion-mastery`](skills/video-motion-mastery/SKILL.md) | 9:16 Video & Motion Engineering | 5-layer Reels/Shorts compositing rules + `spatial_3d_compositor.py` (OpenCV 3D Euler homography & frosted glass cards) + `whisper_to_ass.py` (collision-safe kinetic ASS subtitle generator). |
| [`spatial-editorial-design`](skills/spatial-editorial-design/SKILL.md) | Frontend UI/UX & Broadsheet Portals | GPU-safe spatial glassmorphism, GSAP/3D CSS perspective rules, `prefers-reduced-motion` safeguards, and zero-JS newspaper broadsheet grid architecture. |
| [`uzbekistan-corporate-media-law`](skills/uzbekistan-corporate-media-law/SKILL.md) | Legal Tech & Media Compliance (`UZ`/`RU`) | Statutory compliance checklists for `MChJ`/LLC corporate resolutions (`O'RQ-310`), digital/Telegram advertising rules (`O'RQ-776`), personal data localization (`O'RQ-547`), and bilingual contract drafting. |
| [`uzbek-latin-editorial`](skills/uzbek-latin-editorial/SKILL.md) | Low-Resource NLP & Editorial Orthography | Strict Unicode `U+02BB` (`oʻ`/`gʻ`) vs `U+02BC` (`ʼ`) rules, context-sensitive Cyrillic → Uzbek Latin newsroom transliteration, and `normalize_uzbek_latin.py`. |

## One-Command Installation (Claude Code & Antigravity)

```bash
git clone https://github.com/maksudoliymajlis-alt/claude-studio-skills.git
cd claude-studio-skills
./install.sh
```

Copies all skill directories into `~/.claude/skills/` and `~/.gemini/config/skills/`.

## Testing the Bundled Python Utilities

```bash
echo "O'zbekistonda ma'lumotlar bazasi va san'at loyihalari rivojlanmoqda" | \
  python3 skills/uzbek-latin-editorial/scripts/normalize_uzbek_latin.py
```

## License

MIT
