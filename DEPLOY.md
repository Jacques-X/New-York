# Deploying the New York itinerary to Vercel

The site is plain static HTML in `site/` (no build step, no database, no dependencies).

## Deploy
1. From a terminal:  `cd "site" && npx vercel --prod`
   - Answer the prompts: "Set up and deploy?" Yes. "Link to existing project?" No. Other defaults are fine.
   - Framework preset: Other. Build command: none. Output directory: `.` (the site folder itself).
2. Or: push the `site/` folder to a GitHub repo, import it at vercel.com/new, framework "Other", no build command.

## Updating after itinerary changes
1. Edit `ny_itinerary.tex` (the single source of truth), rebuild the PDF as before.
2. Run `python3 build_site.py` to regenerate `site/index.html`, then redeploy.

## Privacy
- The site is `noindex` and sends `X-Robots-Tag: noindex`, but anyone with the URL can open it.
- Flight booking references (PNRs) are hidden by default. `SHOW_PNR=1 python3 build_site.py` shows them:
  only do that behind Vercel Deployment Protection / password protection.
