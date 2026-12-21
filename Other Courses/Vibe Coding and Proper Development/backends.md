# Going past GitHub Pages: adding a backend
Reference notes for writing lessons: for a later course that follows the [Vibe Coding and Proper Development sketch](course_sketch.md) (decided 21 December 2026: no backend in that course itself). Read this before writing a lesson that goes beyond a static GitHub Pages site.

**Free tiers change often:** the limits below were checked on 18 December 2026. Check the official pages ([at the end](#official-pages-to-recheck)) before a lesson quotes a number.

## Why this comes up
GitHub Pages only serves files (HTML, CSS, JavaScript): no server, no database, no secrets ([why it matters to the class](course_sketch.md#where-it-lives-a-web-app-on-github-pages-open-to-everyone)). So a ticket like "a world high-score table" hits a wall. The usual answer, and the idea to teach: **keep the game on GitHub Pages, and add a separate backend service that the game's JavaScript calls over the internet (HTTPS).**

## Three ways, easiest first

### 1. A ready-made backend: Supabase (or Firebase)
- **What it gives you:** a hosted database (Postgres), logins and file storage, with no server code. The game calls it straight from its JavaScript.
- **Good for:** high-score tables, sign-ups, shared notes, a simple chat, saving progress: most club project ideas.
- **Free plan (Supabase):** 2 active projects; a project **pauses after about a week** without use; a 500 MB database.
- **The big lesson:** the game's code is public, and so is the key it uses to reach Supabase (the "anon" or public key is made to be seen). So the protection is **Row Level Security (RLS)**: turned on for every table, with rules saying who may read and write what. The other key (the "service role" key) must never go in the game's code.
- **Fit:** the first backend lesson. The biggest payoff for the least setting up.

### 2. Small pieces of backend code: Cloudflare Workers
- **What it gives you:** small JavaScript functions that run when called: an API of your own, or a go-between that keeps another service's key out of the browser.
- **Free plan:** 100,000 requests a day (resetting at midnight UTC), 10 ms of computer time per request. Workers KV stores simple key-and-value data: 100,000 reads and 1,000 writes a day.
- **Good for:** what an API is, requests and responses, and keeping secrets out of the browser (as Worker secrets, never in the repo).
- **Not for:** heavy work: 10 ms is very little.
- **Fit:** the second step: "build your own API".

### 3. A real server: Render (or Railway, Fly.io)
- **What it gives you:** a program that keeps running, like Flask (Python) or Express (Node), deployed from a GitHub repo.
- **Free plan quirks (Render):**
  - It **goes to sleep after 15 minutes** without visitors; the next visitor wakes it, which takes about a minute (Render shows a loading page meanwhile).
  - **Its files don't last:** uploads and a local SQLite database are lost whenever it restarts, redeploys or sleeps. Use a real database (Supabase, or Render's free Postgres: 1 GB, deleted after 30 days).
  - Render may restart free services at any time. Don't teach tricks to keep it awake: Render discourages them.
- **Good for:** how servers, routes and frameworks really work.
- **Fit:** the most advanced step.

## A path through them
1. A game on GitHub Pages (as the course sketch does now).
2. Add Supabase: save and load data, then logins, then RLS.
3. A Cloudflare Worker: an API of your own, called from the game, hiding a key.
4. Flask or Express on Render, with a hosted database.

## Rules for every backend lesson
- **Secrets never go in the repo** (ours are public). They go in the service's own secrets or settings. A `.gitignore` for `.env` files from the start.
- **Anything in the game's JavaScript is public.** Teach this before any lesson that uses a key.
- **Lock the data down:** RLS on every Supabase table; check everything that comes in, on a Worker or a server.
- **Club accounts, not personal ones:** every service is set up under the club's account (with the club's GitHub organisation), so projects outlive any one person. Students don't sign up for these services: an adult holds the account, as with the AI ([families.md](families.md)).
- **Warn about free plans:** a paused Supabase project, or Render's minute-long wake-up, isn't a broken game.
- **Check each service's sign-up rules** (including the minimum age) before any lesson asks anyone but an adult to make an account.

## For our club: strangers can write too
A backend means people on the internet can **send** things to the club's game, not just look at it. That's new, and it's a safeguarding question as much as a technical one:
- **A world high-score table with names** lets any stranger put any word on a site with the club's name on it. Safer ways: scores only from the class (logged in through the club's account), or no free text at all (initials from a fixed list, or a random animal name), or nothing shown until an adult has checked it.
- **Nothing personal, from players either:** the course sketch already says don't collect anything about the players. A backend makes it possible, so the class decides together what's stored, who can see it, and when it's deleted.
- **It's a good three amigos question:** "is this OK for anyone in the world to see, **and to send us?**"
- Ask the Club Manager before a backend goes into a lesson (see the sketch's [safeguarding notes](course_sketch.md#safeguarding-to-check-before-anythings-planned)).

## Official pages to recheck
- Supabase pricing: https://supabase.com/pricing
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare Workers pricing: https://developers.cloudflare.com/workers/platform/pricing/
- Render's free plan: https://render.com/docs/free
