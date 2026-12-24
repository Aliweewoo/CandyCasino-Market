# Candy Casino Market

[Daily prices](https://aliweewoo.github.io/CandyCasino-Market/prices.txt) · [Run history](https://github.com/Aliweewoo/CandyCasino-Market/actions/workflows/market.yml)

This is the public price feed for Bonbon Bank in Candy Casino. All prices are in fictional gumdrops. The feed contains no player data.

The first line is `CCM1|day`, with the day counted from 1970-01-01 UTC. The next 30 lines run from oldest to newest in the order `day|BLKCAT|PUG|ROOF`.

| Symbol | Inclusive price range |
| --- | --- |
| BLKCAT | 100–140 |
| PUG | 200–280 |
| ROOF | 300–420 |

The publisher draws each new daily price independently with the operating system's random source. It records each day once, before deploying it. A retry reuses the recorded prices. A missed day is filled on the next successful run. A previous day's prices cannot be used to trade after midnight UTC.

## Operations

GitHub Actions checks shortly after midnight UTC, retries during the first hour, and checks for missed deployments throughout the day. Schedules and caches can delay publication. Only the public feed and a link to it are deployed to Pages.

For manual recovery open **Actions → Daily market → Run workflow** on `main`. If a schedule is disabled, re-enable it first. Always preserve the existing daily record. The publisher fails if the record is malformed or dated in the future.

Run `python3 market.py --check` to validate the current file without changing it.

