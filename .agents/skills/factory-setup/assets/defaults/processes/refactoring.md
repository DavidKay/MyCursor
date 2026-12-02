# Refactoring

Applies when: improving internal structure without intentionally changing observable behaviour.

- Identify the maintenance problem, scope and behaviour that must remain unchanged.
- Establish a baseline using existing tests or appropriate characterisation evidence.
- Prefer small, coherent changes; preserve public contracts and compatibility.
- Compare relevant behaviour before and after the change; run applicable checks.
- Report any intentional behaviour change separately and obtain approval if it expands scope.

Avoid speculative abstractions, unrelated cleanup or new dependencies without a justified need.
