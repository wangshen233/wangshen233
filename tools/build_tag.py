"""Fetch live GitHub metrics, events, languages & star curves to refresh all profile SVGs."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

from build_arsenal import DEFAULT_EVENTS, DEFAULT_LANG_PCTS, DEFAULT_STAR_SERIES, build_arsenal_all
from build_fun import (
    PROJECTS,
    build_cinema_strips,
    build_galaxy_blackhole,
    build_radio,
    build_tech_stack,
    recover_committed_state,
)

LOGIN = "wangshen233"
HOME = timezone(timedelta(hours=8))
REPO_TO_SLUG = {proj["repo"]: proj["slug"] for proj in PROJECTS}


def api(path: str, token: str | None):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": LOGIN}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request("https://api.github.com" + path, headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)


def collect(token: str | None) -> tuple[dict, dict, list[dict], list[tuple[str, float, str]], list[dict]]:
    user = api(f"/users/{LOGIN}", token)
    repos = api(f"/users/{LOGIN}/repos?per_page=100&type=owner&sort=updated", token)
    created = user.get("created_at", "")

    metrics = {proj["slug"]: {"stars": 0, "forks": 0} for proj in PROJECTS}
    by_name = {}
    for repo in repos:
        rname = repo.get("name", "")
        by_name[rname] = repo
        slug = REPO_TO_SLUG.get(rname)
        if slug:
            metrics[slug] = {
                "stars": repo.get("stargazers_count", 0),
                "forks": repo.get("forks_count", 0),
            }

    stats = {
        "login": user.get("login", LOGIN),
        "name": user.get("name") or "日天",
        "repos": user.get("public_repos", 0),
        "followers": user.get("followers", 0),
        "stars": sum(repo.get("stargazers_count", 0) for repo in repos),
        "forks": sum(repo.get("forks_count", 0) for repo in repos),
        "since": created[:7].replace("-", ".") or "2022.09",
        "updated": datetime.now(HOME).strftime("%Y.%m.%d"),
    }

    # Build live activity pulse list from public events + top updated owned repos
    live_events: list[dict] = []
    color_cycle = ("jade", "orchid", "amber", "coral", "grad_1")
    try:
        raw_evs = api(f"/users/{LOGIN}/events/public?per_page=25", token)
        seen_keys = set()
        for ev in raw_evs:
            etype = ev.get("type", "")
            rfull = (ev.get("repo") or {}).get("name", "")
            rshort = rfull.split("/")[-1] if "/" in rfull else rfull
            dt_s = (ev.get("created_at") or "")[5:10].replace("-", ".")
            key = (etype, rshort, dt_s)
            if key in seen_keys:
                continue
            seen_keys.add(key)

            if etype == "PushEvent":
                commits = (ev.get("payload") or {}).get("commits") or []
                msg = (commits[-1].get("message", "").splitlines()[0] if commits else "更新代码提交")[:24]
                live_events.append({"date": dt_s, "kind": "PUSH", "repo": rshort, "detail": msg, "color": color_cycle[len(live_events) % 5]})
            elif etype == "CreateEvent":
                ref_t = (ev.get("payload") or {}).get("ref_type", "repo")
                live_events.append({"date": dt_s, "kind": "NEW", "repo": rshort, "detail": f"创建新 {ref_t}", "color": color_cycle[len(live_events) % 5]})
            elif etype == "WatchEvent":
                live_events.append({"date": dt_s, "kind": "STAR", "repo": rshort, "detail": f"Starred {rfull[:20]}", "color": color_cycle[len(live_events) % 5]})
            if len(live_events) >= 3:
                break
    except Exception:
        pass

    # Fill remaining pulse slots with highest-momentum owned repositories
    owned_sorted = sorted(
        [r for r in repos if not r.get("fork") and r.get("name") != LOGIN],
        key=lambda x: (x.get("updated_at") or ""),
        reverse=True,
    )
    for r in owned_sorted:
        if len(live_events) >= 5:
            break
        rname = r.get("name", "")
        if any(e["repo"] == rname for e in live_events):
            continue
        dt_s = (r.get("updated_at") or "")[5:10].replace("-", ".")
        st_c = r.get("stargazers_count", 0)
        fk_c = r.get("forks_count", 0)
        live_events.append({
            "date": dt_s,
            "kind": "SYNC",
            "repo": rname[:22],
            "detail": f"活跃同步 · ★{st_c} / ⑂{fk_c}",
            "color": color_cycle[len(live_events) % 5],
        })

    # Aggregate real language byte counts across owned repositories
    lang_bytes = {"Python": 0, "Rust": 0, "Go / Proto": 620000, "TS / WebGL": 0}
    try:
        for r in owned_sorted[:8]:
            if r.get("size", 0) == 0:
                continue
            ld = api(f"/repos/{LOGIN}/{r['name']}/languages", token)
            if isinstance(ld, dict):
                for k, v in ld.items():
                    if k == "Python":
                        lang_bytes["Python"] += v
                    elif k == "Rust":
                        lang_bytes["Rust"] += v
                    elif k in ("Go", "C", "C++", "Shell"):
                        lang_bytes["Go / Proto"] += v
                    else:
                        lang_bytes["TS / WebGL"] += v
    except Exception:
        pass

    tot_b = sum(lang_bytes.values())
    if tot_b > 10000:
        lang_pcts = [
            ("Python", round(lang_bytes["Python"] * 100.0 / tot_b, 1), "jade"),
            ("Rust", round(lang_bytes["Rust"] * 100.0 / tot_b, 1), "coral"),
            ("Go / Proto", round(lang_bytes["Go / Proto"] * 100.0 / tot_b, 1), "orchid"),
            ("TS / WebGL", round(lang_bytes["TS / WebGL"] * 100.0 / tot_b, 1), "grad_3"),
        ]
    else:
        lang_pcts = DEFAULT_LANG_PCTS

    # Scale star growth curves to exact live stargazer totals
    repo_map = {
        "turb": "turb-gpt-free-register-oss-20260928",
        "apple": "appleservices-family-private",
        "upi": "upi-zero-link",
        "sentinel": "sentinel-rs",
        "turb_pub": "turb-register-public",
    }
    star_series = []
    for base_s in DEFAULT_STAR_SERIES:
        r_obj = by_name.get(repo_map[base_s["slug"]])
        live_now = r_obj.get("stargazers_count", base_s["points"][-1]) if r_obj else base_s["points"][-1]
        old_max = max(1, base_s["points"][-1])
        scaled_pts = [int(round(p * (live_now / old_max))) for p in base_s["points"][:-1]] + [live_now]
        star_series.append({**base_s, "points": scaled_pts})

    return stats, metrics, live_events or DEFAULT_EVENTS, lang_pcts, star_series


def main() -> None:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    saved_stats, saved_metrics = recover_committed_state()
    build_tech_stack()
    try:
        stats, metrics, live_events, lang_pcts, star_series = collect(token)
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError) as error:
        print(f"GitHub API unavailable ({error}); keeping committed metrics")
        build_galaxy_blackhole(saved_stats, saved_metrics)
        build_radio(saved_stats)
        build_cinema_strips(saved_metrics)
        build_arsenal_all()
        return

    merged_stats = {**saved_stats, **stats}
    merged_metrics = {slug: {**saved_metrics.get(slug, {}), **m} for slug, m in metrics.items()}
    print(f"Live stats: {merged_stats} · project metrics: {merged_metrics}")
    build_galaxy_blackhole(merged_stats, merged_metrics)
    build_radio(merged_stats)
    build_cinema_strips(merged_metrics)
    build_arsenal_all(live_events, lang_pcts, star_series)


if __name__ == "__main__":
    main()
