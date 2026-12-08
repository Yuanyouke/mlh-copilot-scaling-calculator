# Parallel Scaling Calculator

A dependency-free Python CLI for comparing runtimes in parallel computing.

```console
$ python3 scaling.py 120 40 4
Speedup: 3.000x
Efficiency: 75.0%
```

Inputs are baseline seconds, parallel seconds, and worker count. If the baseline used more than one worker, give its count with `--baseline-workers`. The speedup is baseline time divided by parallel time. Efficiency divides that speedup by the ratio of parallel to baseline workers. Use comparable workloads and the same timing boundary for both measurements.

Initial implementation generated in GitHub Copilot Free Chat for the MLH Open Source Week challenge. Validation was tightened and ten checks were run locally, covering normal and multi-worker baselines, invalid inputs, and CLI error handling. The sample times are illustrative, not benchmark results.
