from typing import List, Tuple
from app.schemas.writer import GeneratedBlog


def score_article(article: GeneratedBlog, primary_keyword: str) -> Tuple[int, List[str]]:
    """
    Score the article on SEO/AEO criteria (0-100).
    Returns (score, list_of_issues_for_rewrite_feedback).
    """
    score = 0
    issues = []

    # Section count — 25 pts
    section_count = len(article.sections)
    if section_count >= 5:
        score += 25
    else:
        score += section_count * 5
        issues.append(f"Need at least 5 H2 sections; currently have {section_count}. Add more substantive H2 sections.")

    # Word count — 20 pts
    words = len(article.markdown.split()) if article.markdown else 0
    if words >= 2500:
        score += 20
    elif words >= 1500:
        score += 13
        issues.append(f"Article is {words} words; expand to at least 2500 words with more depth in each section.")
    elif words >= 800:
        score += 6
        issues.append(f"Article is too short ({words} words); needs to be at least 2500 words.")
    else:
        issues.append(f"Article is critically short ({words} words); write a full 2500-3500 word article.")

    # Meta title — 10 pts
    if article.meta_title and 10 <= len(article.meta_title) <= 60:
        score += 10
    elif article.meta_title:
        score += 5
        issues.append(f"Meta title is {len(article.meta_title)} chars; keep it under 60 characters.")
    else:
        issues.append("Missing meta_title. Write a concise SEO title under 60 characters.")

    # Meta description — 10 pts
    if article.meta_description and 50 <= len(article.meta_description) <= 160:
        score += 10
    elif article.meta_description:
        score += 5
        issues.append(f"Meta description is {len(article.meta_description)} chars; keep it 50-160 characters.")
    else:
        issues.append("Missing meta_description. Write a compelling 50-160 character description.")

    # FAQ — 15 pts
    faq_count = len(article.faq)
    if faq_count >= 5:
        score += 15
    elif faq_count >= 3:
        score += 9
        issues.append(f"Only {faq_count} FAQ items; add at least 5 detailed FAQ questions and answers.")
    else:
        issues.append(f"Only {faq_count} FAQ items; add at least 5 FAQ items with detailed answers (40-80 words each).")

    # Primary keyword in title — 10 pts
    if primary_keyword and article.title and primary_keyword.lower() in article.title.lower():
        score += 10
    elif primary_keyword:
        issues.append(f"Primary keyword '{primary_keyword}' is not in the article title. Include it naturally.")

    # Internal links — 5 pts
    if len(article.internal_link_suggestions) >= 3:
        score += 5
    else:
        issues.append("Add at least 3 internal link suggestions (anchor text → page path).")

    # Image prompts — 5 pts
    if len(article.image_prompt_suggestions) >= 2:
        score += 5
    else:
        issues.append("Add at least 2 detailed image prompt suggestions for the article.")

    return min(score, 100), issues
