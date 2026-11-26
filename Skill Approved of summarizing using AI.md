### obsidian-github-notes

Write and format technical lecture summaries and study notes for Obsidian and GitHub with structured Arabic headings, exact quotes, timestamps, relative image paths, captions, and clean external links. Use whenever the user asks to summarize a lecture, video, or topic for their notes or study vault.

#### Instructions

# obsidian-github-notes

Create structured Arabic technical summaries and study notes formatted for Obsidian vaults and GitHub repositories.

## When to Use

Use this skill when the user asks to summarize a lecture, video, textbook section, or technical topic into study notes or markdown for their vault or repository.

## Steps

1. **Open with a clear note header and source block.** Start with the source or note title, a concise introductory line stating what is being summarized, and a bulleted source link using standard markdown link syntax `[link text](URL)` rather than double brackets around external URLs.
2. **Organize with numbered major headings and horizontal dividers.** Group technical content under numbered sections (`## 1. ...`, `## 2. ...`) separated by `---` horizontal rules for scannability.
3. **Include exact quotes and timestamps.** Preserve key verbatim quotes from the source material in blockquotes (`> "..."`) and attach timestamps in square brackets `[HH:MM:SS]` or `[MM:SS]` where available. Keep exact quote wording intact.
4. **Format images and captions for Obsidian and GitHub compatibility.** Place each image reference using a clean relative path or standard image syntax on its own line, followed immediately by a plain caption line directly beneath it (without wrapping image paths or captions in double brackets `[...](...)` or extra markdown formatting). When summarizing from a conversation or tool output where an image reference is available, use the relative attachment path pattern or standard markdown image syntax consistently.
5. **Keep technical terms clear and structured.** Retain standard English technical terms alongside Arabic explanations (such as `SDLC`, `UI`, `UX`, `ERD`, `Unit Testing`, `Integration Testing`, `System Testing`, `User Acceptance Testing`, `Black-box`, `White-box`), and use nested bullet points or numbered lists cleanly.

## Gotchas

- **Avoid double brackets around external links or image paths.** Do not write `[[https://...]]` or `[path/to/image.png](path/to/image.png)`; use standard markdown links `[label](URL)` for external links and plain relative paths or standard image lines followed by a caption line on the next line.
- **Avoid blank lines before lists.** Always place a blank line before a bulleted or numbered list so markdown parsers render lists cleanly.
- **Avoid em-dashes and en-dashes.** Use standard hyphens `-` or periods `.` instead of em-dashes or en-dashes.
- **Do not alter quote wording.** Keep quoted passages faithful to the source transcript or text.