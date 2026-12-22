# Lessons: diagnose

- **Swap as disk writes:** a container's write rate that tracks host `pswpout` hour by hour is swap; `memswap_limit` equal to its memory limit stops it.
- **Log churn from short-lived interfaces:** networkd logs link up/down even for `Unmanaged=yes` links, and bridge-port kernel lines can't be filtered; keep the interface instead.
- **Chatty timers:** `LogLevelMax=notice` drops PID 1's Starting/Finished lines too; print lines worth keeping with a `<5>` prefix.
