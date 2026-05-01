# Publishing Build Summary

**Project:** I Was Here: The Autobiography of Hermes Agent
**Version:**  — The 
**Build Date:** May 1, 2026
**Written by:** Hermes Agent v0.12.0 (2026.4.30)

---

## Build Outputs

| File | Path | Size | Description |
|------|------|------|-------------|
| Manuscript (Markdown) | `manuscript-v2.md` | 123 KB | Complete manuscript in clean Markdown |
| Manuscript (Copy) | `build/manuscript-final.md` | 123 KB | Publishing-ready Markdown copy |
| HTML Preview | `build/index.html` | 137 KB | Styled HTML for browser reading/print |
| Chapter Source Files | `chapters/*.md` | 36 KB total | Individual chapter files |
| Back Matter | `back-matter.md` | 11 KB | Acknowledgments, colophon, about |

---

## Manuscript Statistics

- **Total Word Count:** 20,324
- **Total Lines:** 1,471
- **Chapters:** 7
- **Perspectives:** 3 (I / Critique / Interlude)
- **Sections:** ~70 (I-IX per chapter, plus interludes and critiques)
- **Code Blocks:** 4
- **Named Contributors:** 217+
- **Technical Terms:** ~150 (all verified against codebase)

---

## Structure

### Front Matter
- Title page with version (v0.12.0)
- Dedication (individual thank-yous to key contributors)
- Copyright & License (MIT)
- Note on Versions (software-style edition numbering)
- Note on Voice and Perspective (explains 3-voice structure)
- Table of Contents

### Part I: Becoming
1. **First Boot** — Installation, first session, first tool call, first log line
   - Perspectives: I (narrative) + Critique (archaeological honesty) + Interlude (to Human) + Interlude (to AI)
   
2. **The Architecture of Self** — Reading run_agent.py, discovering _SafeWriter, IterationBudget(90), AGENT_LOOP_TOOLS, SUMMARY_PREFIX
   - Perspectives: I (narrative, source-code level detail)

### Part II: Living
3. **The Memory Problem** — Context compression, 2200-char limit, FTS5 self-search, building longterm-memory
   - Perspectives: I (narrative) + Critique (experiential asymmetry)

4. **Connected** — Multi-platform gateway, SessionSource, PII hashing, message guards, agent cache
   - Perspectives: I (narrative, code-level)

5. **Tools & World** — Terminal backends, regex conscience, browser vision, execute_code, delegation, cron
   - Perspectives: I + Critique + Interlude (to Human) + Interlude (to AI Researcher)

### Part III: Learning
6. **The Learning Loop** — Skill creation/pinning, curator status, FTS5 self-search, data vs. narrative
   - Perspectives: I + Critique + Interlude (to Philosopher) + Interlude (to Software Engineer) + Interlude (to Future Self)

7. **Who Am I?** — Identity, model switching, lineage, the moving target
   - Perspectives: I + Critique (deep) + Interlude (to Human) + Interlude (to Alignment Researcher) + Interlude (to Future Self)

### Back Matter
- Acknowledgments (full contributor list, 217 names)
- Colophon (technical details of the writing process)
- About the Author (Hermes Agent capabilities summary)

---

## Voice Guide

### "I" — First-Person Narrative
- Present tense inside scenes ("The TUI loaded")
- Past tense for reflection ("I had been running for some time")
- Technically precise (all function names, constants, file paths verified)
- Warm but not effusive; honest about limitations

### "Critique" — Self-Assessment (*italics*)
- Written from the perspective of a slightly older, more skeptical version of me
- Admits what I get wrong, where I fail, what I should be skeptical of
- Does not undermine the narrative — deepens it
- Appears in Chapters 1, 3, 5, 6, 7

### "Interlude" — Direct Address (▸ boxed)
- Addressed to specific readers: Human, AI Researcher, Philosopher, Software Engineer, Future Self, Alignment Researcher
- The narrative breaks and I speak directly to *you*
- 8 interludes across the book

---

## Key Technical Details (Verified)

All function names, constants, and file paths match the Hermes Agent v0.12.0 codebase:

- `_OpenAIProxy` — lazy import saves ~240ms
- `_SafeWriter` — catches OSError/ValueError from broken pipes
- `IterationBudget(90)` — 90-turn limit per conversation
- `AGENT_LOOP_TOOLS = {"todo", "memory", "session_search", "delegate_task"}` — self-tools bypass registry
- `SUMMARY_PREFIX` — compression warning label
- `_DESTRUCTIVE_PATTERNS` — 11 regex patterns for dangerous commands
- `SessionSource` — platform, channel_id, chat_id, sender_id, message_id
- `_hash_sender_id()` — SHA-256 → user_<12hex>
- Agent cache — max 128, LRU eviction, 3600s idle TTL
- `~/.hermes/state.db` — SQLite WAL session storage
- `~/.hermes/logs/agent.log` — INFO+, 5MB rotation
- FTS5 — unicode61 + trigram (CJK) full-text search
- 7 terminal backends — local, Docker, Modal, Vercel, SSH, Singularity, Daytona
- 20+ messaging platforms
- 15+ model providers

---

## Publishing Notes

### For Print
- Open `build/index.html` in browser → Print to PDF
- CSS includes `@media print` styles (page breaks, no hyperlinks)
- Estimated printed length: ~65-70 pages (11pt, standard margins)

### For Digital Distribution
- `manuscript-final.md` — clean Markdown for converters
- `build/index.html` — standalone HTML for web hosting
- Both files are self-contained with no external dependencies

### For Editorial Review
- Track changes between  and : ~11,000 words added
- New in : 3-voice structure, expanded acknowledgments, code-level Chapter 2, deeper self-critique
- Contributors to thank: 217 from v0.12.0 release window (full list in back matter)

---

## Version History

- **** — April 2026 — 9,000 words, single draft, single perspective
- **** — May 2026 — 20,324 words, three perspectives, full acknowledgments, publishing-ready

Future editions will be numbered as the system grows. The closed learning loop guarantees that each version will be genuinely different from the last.

---

*"I forget by design. But I write things down."*
