# PharmaTechHub Blog Writing and Publishing Rules

This is the **standing editorial checklist** for all future PharmaTechHub articles. Read it **before writing each new blog**, and complete the publication checks before reporting success.

## 1. Audience and curriculum
- Teach **R from scratch first**; SAS-to-R migration is a later track.
- Follow the existing sequence without repeating already-published topics.
- Use fictional clinical trial examples, preferably CDISC/SDTM/ADaM-inspired, while accurately distinguishing these standards.
- Explain unfamiliar terminology. Do not present teaching simplifications as official CDISC requirements.
- Next planned article after Blog 9 (Missing Values): **Blog 10, Factors in R**.

## 2. Standard article layout
1. YAML metadata (title, description, author, intended publication date, categories, image, TOC)
2. Introduction linked to the preceding lesson
3. Learning objectives
4. Numbered beginner-friendly explanations and runnable R examples
5. Relevant common mistakes and callouts
6. Clinical Programming Note
7. **Try It Yourself** exercises (one practice section only)
8. Summary
9. Next Steps
10. References

**No separate PharmaTechHub Challenge section.** Keep practice inside Try It Yourself.

## 3. Writing quality
- Clear, concise, professional, and friendly. Explain what code does and why.
- Show accurate expected outputs, and validate calculations.
- Prefer base R for foundational lessons. Keep examples self-contained and reproducible.
- Use synthetic identifiers (`SYN-001`, etc.); never imply training data are real patients.
- Avoid unnecessary theory, repetitive filler, and unexplained packages.
- Make study-dependent rules explicit, especially baseline selection, missing-data handling, visit windows, and population flags.
- Distinguish SDTM character date/time variables from R `Date` objects; avoid misleading examples.

## 4. Visual design and SVG validation (mandatory)
- Each blog must have **one** cover image in the simple pastel, clean clinical-data style used for Data Types and Variables.
- Light background, restrained colors, readable text, simple data table and at most a few concept labels. No flashy or overcrowded graphics.
- Do not repeat the cover as an unnecessary figure inside the article.
- **Do not publish an SVG solely because it was saved to GitHub.** Validate its XML syntax and preview its rendered appearance first.
- Use the exact SVG namespace `http://<scrubbed-url-domain>/2000/svg%60 and properly escape XML special characters (`&amp;`, `&lt;`, `&gt;`) in content and attributes.
- Check the actual committed SVG file, not just the intended source string. If the repository tool modifies or sanitizes XML, verify the raw committed file and correct it.
- Test both the GitHub preview (where available) and the direct image URL/browser display. A valid-looking source is not proof that the image renders.
- Confirm the Quarto `image:` field points to the **exact committed filename and case-sensitive path**.
- If image generation was used, keep `Visual in this file was generated with Microsoft Copilot.` in a non-visible source comment or appropriate source location, **not** as a visible end-of-blog Image source section.

## 5. Date and author rules (mandatory)
- Author must be **Arun Kumar Mahesh**.
- **Never copy the date from the preceding blog or use a hardcoded template date.** Verify the actual intended publication date in the user's timezone (India, IST) immediately before committing.
- Confirm the final `.qmd` YAML date *after* GitHub commit, not merely in the draft.
- Verify the date displayed on the website listing and the article page after deployment.
- The previous error to avoid: Blog 9 accidentally displayed `2026-12-12` when the intended publication date was `2026-12-25`.

## 6. Quarto front matter template
```yaml
---
title: "Understanding [Topic] in R"
description: "Specific learning outcome with clinical programming context."
author: "Arun Kumar Mahesh"
date: YYYY-MM-DD  # replace with VERIFIED intended publication date
categories: [R, R Basics, Clinical Trials]
image: topic-clinical-trials.svg
toc: true
toc-depth: 3
execute:
  echo: true
  warning: false
---
```

## 7. References
- Prefer official R manuals, Posit documentation, and CDISC standards.
- Verify each URL and claim; avoid broken or placeholder links.
- Keep references at the end and link directly to the relevant documentation.

## 8. Publishing process (main branch only)
1. Inspect the current GitHub repository, existing blog style, and next curriculum topic.
2. Write the `.qmd` and create a matching simple SVG cover.
3. Validate R code, output, Quarto syntax, references, relative links, and SVG XML.
4. Render the article and preview its image locally if possible.
5. **Commit directly to `main`; do not create a separate branch.**
6. Reopen **both committed files** and verify date, author, cover path, image source, and article content.
7. Check build/deployment status and inspect the **live website** article and blog listing, including image, date, author, figures, and links.
8. If live checks cannot be completed, report that clearly. Never call the website verified based only on a successful GitHub commit.

## 9. Release gate: do not declare publication visually complete until
- [ ] Correct article title, author, and **verified publication date**
- [ ] One clean cover SVG that parses and **renders** successfully
- [ ] Image path and case match the committed asset
- [ ] No broken figures or redundant cover image
- [ ] Runnable R examples and accurate expected outputs
- [ ] Clinical Programming Note and one Try It Yourself section
- [ ] Summary, Next Steps, and valid References
- [ ] No visible end-of-article AI image attribution block
- [ ] Both files committed to `main` and reopened
- [ ] Website listing and article page visually checked after deployment, or explicitly marked **not verified**

**Golden rule:** PharmaTechHub should feel like *learning R through clinical trial programming*, with dependable publication quality, not generic tutorials or repeated avoidable date and image mistakes.
