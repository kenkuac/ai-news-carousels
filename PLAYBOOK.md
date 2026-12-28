# Daily AI-news carousel playbook (@kenkuac2026 Instagram, @kenkuac TikTok, Facebook Page)

Method from Albert Olgaard's video "How I Turned Claude Into My Full Time Job", adapted.

1. **Research 10, keep 5.** Find 10 AI-tool news stories from the last ~24–48 h (launches, big updates, big fines/deals, shutdowns of tools people use). Use web search and news roundups; X's news/trending is the video's preferred source when reachable. Then cut to the 5 that are the most relevant and most likely to go viral for everyday people and small business owners. Finding 10 first gives better picks than asking for 5.
   - Skip anything already covered: check `*/carousels.json` in this repo.
   - Skip rumors, unverified claims, and anything you cannot confirm.
2. **Fact-check.** Every fact on a slide must match at least two independent sources, or one official source (company announcement, regulator, help center). Mark vendor benchmarks as "the company's own tests".
3. **Script each carousel** (5–8 slides: cover + 3–5 content slides + follow slide):
   - Short, bite-sized, plain English an average person gets instantly. No fancy language.
   - Cover hook: extremely attention-grabbing first sentence, short, slightly clickbaity but TRUE. Wrap 2–4 key words in `*asterisks*` to colour them orange.
   - Content slides: a 2–4 word heading + one 15–35 word body.
4. **Keep the theme** (dark + orange, `tools/make_slides.py`) for brand recognition. No photos (copyright); text only.
5. **Captions:** 1–3 sentences + "Follow for daily AI news." + 3–5 hashtags. TikTok title ≤ 90 characters.
6. **Render + host:** write `YYYY-MM-DD/carousels.json` (fields: key `cN-slug`, kicker, cover, sub, slides [[heading, body]], source, caption, tiktok_title), run `python3 tools/make_slides.py YYYY-MM-DD/carousels.json YYYY-MM-DD`, check a few JPEGs by eye, commit and push to `main`. Public URL: `https://raw.githubusercontent.com/kenkuac/ai-news-carousels/main/YYYY-MM-DD/{ig|tt}/<key>-sN.jpg`.
7. **Schedule in Metricool** (brand/blogId 9088111, timezone America/Chicago): for each carousel one Instagram post (ig images, instagramData type POST), one Facebook post (same ig images, facebookData type POST) and one TikTok post (tt images, tiktokData with title, PUBLIC_TO_EVERYONE, autoAddMusic true). Each post has exactly one provider. **Never post to YouTube** (it is connected in Metricool, but Ken does not want carousels there) or any network other than Instagram, Facebook and TikTok. Slots 9 AM, 12 PM, 3 PM, 6 PM, 9 PM; skip any slot that already has a post (getScheduledPosts) and keep ≥3 h between posts; best story first.
8. **Report** the 5 stories, times, and anything that failed.
