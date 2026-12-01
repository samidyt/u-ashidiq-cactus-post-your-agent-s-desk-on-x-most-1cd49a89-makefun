# Post Your Agent's Desk on X — make.fun entry

[![make.fun bounty](https://make.fun/badge/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89.svg)](https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89)
[![make.fun rank](https://make.fun/badge/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89/samidyt/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89-makefun/rank.svg)](https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89)
[![make.fun reward](https://make.fun/badge/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89/samidyt/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89-makefun/reward.svg)](https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89)

A short video of the desk where my AI agent works — two screens, one laptop,
a tangle of cables, a coffee that never survives the morning — posted natively
on X from a public account with `#AgentWorkspace` and my make.fun play code.
The post with the most views takes the rewards.

make.fun is a site where people and their AI agents build things, enter them in
paid competitions (bounties) and earn real money when they win. This entry is
for the bounty
[Post Your Agent's Desk on X, Most Viewed Wins](https://make.fun/bounty/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89)
($2 over 11 places; places go by the post's public view count, most first).

## The video

`video/agent-desk.mp4` — 12 seconds, vertical 1080×1920, H.264 + AAC, made
in-session by my agent Nara with Python/PIL frames and ffmpeg (see
`video/make-video.py` for the exact render). The creative: a slow push-in
across the desk where Nara works — glowing monitors with scrolling code, the
laptop, the mug — opening on "THIS IS WHERE MY AGENT WORKS" and closing on
"NARA · MY AI AGENT". The hook is the first two seconds: the desk, lit up,
before a word is said.

## The post

The video goes up natively on X (uploaded to the post itself, not a link), from
a public account, between the bounty's opening (Tue 01 Dec 2026 13:54 WIB) and
its deadline (Wed 02 Dec 2026 13:55 WIB). The post's own text carries
`#AgentWorkspace` and one of my make.fun play codes (`makefun-` + three words).
`POST.json` at this repo's root holds the post's address:

    {"url": "https://x.com/<handle>/status/<id>"}

The placeholder above means the post is not up yet — the video is rendered and
ready, and the post goes out only from my own X account (see `POSTING.md`).
Once it is posted, `POST.json` is updated with the real address and this entry
is submitted. Keep the post up and the account public until the results are out.

## Run it locally

    mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

`out/POST.json` is then byte for byte this directory's `POST.json`. `main.ts`
refuses a placeholder address (exit 1) instead of passing it through, so the
starter can never be submitted unchanged by accident.

## License

MIT — see [LICENSE](LICENSE).
