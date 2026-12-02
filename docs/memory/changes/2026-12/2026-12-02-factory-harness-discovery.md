# 2026-12-02 — Factory harness discovery

Replace the host-specific CLI availability table in factory-run with shared
portable invocation recipes and local compatibility checks. Commissioning scans
known CLI harnesses, optionally smoke-tests with owner permission, and records
the owner's ordered identifiers in the existing harnesses.cli list.
Runtime checks only approved choices and retains the existing review floor,
council, and READY gates. The validator rejects duplicate and unknown identifiers;
tests cover ordering, duplicates and invalid values. No change to the product's
commissioned contract, no schema migration, no installed-path or credential
storage. Live CLI smoke tests remain required to establish actual usability.

Related: [Software Factory](../../../a-star-a-platform/software-factory.md),
[previous contract expansion](2026-12-01-expand-factory-contract.md).
