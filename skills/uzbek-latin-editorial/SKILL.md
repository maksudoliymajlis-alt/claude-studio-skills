---
name: uzbek-latin-editorial
description: >-
  Orthographic, typographic, and journalistic style guide for Uzbek Latin (O'zbek lotin alifbosi),
  lossless Cyrillic-to-Latin newsroom transliteration, and Unicode apostrophe normalization.
---

# Uzbek Latin Editorial & Orthographic Normalization Skill

Use this skill whenever generating, translating, rewriting, or proofreading Uzbek-language interfaces, articles, official documents, or media posts.

## 1. Strict Unicode Apostrophe Distinction (`ʻ` vs `ʼ`)

Standard ASCII straight quotes (`'`) break search indexing, word boundaries, and professional typography in Uzbek Latin. Enforce exact Unicode characters:

- **`Oʻ` / `oʻ` and `Gʻ` / `gʻ`** use **U+02BB** (*Modifier Letter Turned Comma* `ʻ`):
  - Correct: `Oʻzbekiston`, `oʻzgarish`, `gʻoya`, `toʻlov`, `qoʻmita`
  - Incorrect: `O'zbekiston`, `O‘zbekiston` (left single quote U+2018 is acceptable fallback in legacy fonts, never right quote `’` or backtick `` ` ``)
- **Tutuq belgisi (glottal stop)** uses **U+02BC** (*Modifier Letter Apostrophe* `ʼ`):
  - Correct: `maʼlumot`, `eʼlon`, `masʼuliyat`, `sanʼat`, `taʼlim`

## 2. Context-Sensitive Cyrillic → Uzbek Latin Rules

Never perform naive 1-to-1 character replacement on Uzbek Cyrillic (`Ўзбек кирилл`):
- **`Е / е`**: Word-initial or post-vowel/post-`ъ`/`ь` → `Ye / ye` (`Европа` → `Yevropa`, `янги лойиҳа ечими` → `yechimi`); post-consonant → `e` (`меҳнат` → `mehnat`).
- **`Ц / ц`**: Word-initial or post-consonant → `s` (`цех` → `sex`, `акция` → `aksiya`); intervocalic (between two vowels) → `ts` (`конституция` → `konstitutsiya`, `милиция` → `militsiya`).
- **`С + Ҳ`** adjacency: Insert `ʼ` only when separating distinct phonemes vs digraph `sh` (`исҳак` → `isʼhoq`).
- **Preserve Untouchable Tokens:** Never transliterate `@telegram_handles`, URLs, hashtags, or ISO currency/ticker codes.

## 3. Newsroom Register

- Lead with verified facts, dates, figures, and official institution names before commentary.
- Avoid decorative emoji clutter in analytical and public-policy reporting.
