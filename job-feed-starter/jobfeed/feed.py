"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, os, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

_DEFAULT_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "jobs.json")


def load(path=None):
    with open(path or _DEFAULT_PATH) as f:
        return json.load(f)


def _squash(text):
    return " ".join(str(text).split())


def normalize_city(city):
    c = _squash(city)
    return CITY_ALIASES.get(c.lower(), c.title())


def min_years(experience):
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None


def is_fresher(job):
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    seen, out = set(), []
    for j in jobs:
        k = (_squash(j["company"]).casefold(), _squash(j["title"]).casefold(), normalize_city(j["city"]).casefold())
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    if fresher_only:
        results = fresher_feed(jobs)
    else:
        results = [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    if city and city.strip():
        want = normalize_city(city).casefold()
        results = [j for j in results if j["city"].casefold() == want]
    if role_contains and role_contains.strip():
        needle = _squash(role_contains).casefold()
        results = [j for j in results if needle in _squash(j["title"]).casefold()]
    results.sort(key=lambda j: j["id"])
    results.sort(key=lambda j: j["posted_on"], reverse=True)
    return results