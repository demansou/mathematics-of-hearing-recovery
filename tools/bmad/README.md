# BMad ticket tooling

These three unmodified Python scripts come from [BMad Method, revision 466d382](https://github.com/bmad-code-org/BMAD-METHOD/tree/466d3822ba28eeff215d08a52500b2aa4df06cf3/skills/method/bmod-method/scripts). The accompanying [MIT license](LICENSE) and [attribution](CONTRIBUTORS.md) apply to this vendored software. The research materials have separate provenance.

This repository uses the file-based ticket store with explicit project and initiative paths. The ticket manager and specification linter work offline with Python and PyYAML. No global agent installation is required. The repository wrapper is [work.py](../work.py).

To upgrade, open a repository ticket, review the upstream diff, copy the three files and license materials from one immutable revision, update this pin and the hashes below, and run the workflow tests against both initiatives.

```text
8fde5bcdae46eb172a06face521b23b8cc883db1a56e71533efa5572154620ec  frontmatter.py
09b89ef6cd5e51ae918cca81533bcc079d64014b1f964b9f11a9ef87a1aceac4  spec_lint.py
d3cee30d72a44a3f82516cd7ac2ac0b7a8ef314fe51896201171bc527acc933d  tickets.py
```
