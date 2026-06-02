# Phase 5 One-Command Operator Launch

Generated: `2026-05-31T22:55:02Z`

## Summary

- Script present: `True`.
- Manifest exposes check command: `True`.
- Manifest exposes launch command: `True`.
- Read-only check: `15/15` passed, failed `0`.
- Start-services launch: `16/16` passed, failed `0`.
- Board task column at generation time: `review`.
- Blocking failures: `0`.

## Commands

```bash
python3 $HAPA_SPACE_ROOT/scripts/operator_alpha_launch.py
python3 $HAPA_SPACE_ROOT/scripts/operator_alpha_launch.py --start-services --open-unity
```

## Reports

- Launch report: `/tmp/hapa_operator_alpha_launch_report.json`.
- Check report: `/tmp/hapa_operator_alpha_check_report.json`.

## Safety

- No credentials, paid external actions, destructive cleanup, dataset writes, prefab writes, persistent scene writes, canon promotions, or generated asset promotions were performed by this proof generator.

## Blocking Failures

- None.
