# Practice in Manifold

[Manifold](https://arefabdala.github.io/gas-dynamics-game/) is a gas system lab: you build a system from sources, regulators, valves, pipes and relief valves, run it, and watch pressure, flow and temperature through it. Its code missions check your design against the B31 rules on this site and, when a rule is broken, name the paragraph, say by how much, and show the numbers in the rule's equation.

## Code missions

Each link opens the mission in Manifold.

| Mission | What you do | Code and paragraphs |
| --- | --- | --- |
| [Code Line](https://arefabdala.github.io/gas-dynamics-game/#mission=code-line) | Set a station regulator so a line, part of it now Location Class 3, stays within its design pressure, and protect it when the regulator fails open | B31.8-2016 design pressure (para. 841.1.1) and overpressure protection (845, buildup limits in 845.4.1) |
| [Pneumatic Test](https://arefabdala.github.io/gas-dynamics-game/#mission=pneumatic-test) | Leak test a process spool with nitrogen: bring it into the test window, hold it, and set its relief device | B31.3-2020 pneumatic test (345.5.4), relief device (345.5.2) and hold time (345.2.2(a)) |
| [Strength Test](https://arefabdala.github.io/gas-dynamics-game/#mission=strength-test) | Strength test a new X42 gas pipeline in Location Class 2 with air and hold it for 2 hours | B31.8-2016 strength test (Table 841.3.2-1) and its hold (841.3.2(d)) |

Read the rules first on the [B31.8 page](b31-8.md) and the [B31.3 page](b31-3-b31-12.md).

## The rules in short

**Design pressure** of steel pipe, B31.8-2016 para. 841.1.1:

\[ P = \frac{2 S t}{D}\, F E T \]

\(S\) is SMYS (psi), \(t\) wall (in.), \(D\) outside diameter (in.), \(F\) the design factor, \(E\) the joint factor and \(T\) the temperature factor.

**Buildup after a regulator fails open**, B31.8-2016 para. 845.4.1. For a line above 72% of SMYS at its MAOP:

\[ p_{\max} = 1.04\, P_\text{MAOP} \]

At or below 72% of SMYS, the lesser of:

\[ 1.10\, P_\text{MAOP} \quad\text{or}\quad p \text{ at } 75\% \text{ SMYS} \]

**Pneumatic leak test**, B31.3-2020 para. 345.5.4, with \(P_D\) the design pressure:

\[ 1.10\, P_D \le P_T \le 1.33\, P_D \]

**Test relief device set pressure**, B31.3-2020 para. 345.5.2:

\[ p_\text{set} \le P_T + \min(50\ \text{psi},\ 0.10\, P_T) \]

## Numbers Manifold checks

These are the values in [`b31-rules.json`](../data/b31-rules.json), the one file Manifold's copy is checked against. A build check (`scripts/check_rules.py`) fails if a number there is missing from the Value column, or a paragraph from the Where column.

| What | Value | Where (edition) |
| --- | --- | --- |
| Design factor F, Location Class 1 Division 1 | 0.80 | Table 841.1.6-1 (B31.8-2016) |
| Design factor F, Location Class 1 Division 2 | 0.72 | Table 841.1.6-1 (B31.8-2016) |
| Design factor F, Location Class 2 | 0.60 | Table 841.1.6-1 (B31.8-2016) |
| Design factor F, Location Class 3 | 0.50 | Table 841.1.6-1 (B31.8-2016) |
| Design factor F, Location Class 4 | 0.40 | Table 841.1.6-1 (B31.8-2016) |
| Temperature factor T, steel, 250°F and below | 1.000 at 250°F | Table 841.1.8-1 (B31.8-2016) |
| Temperature factor T, steel | 0.967 at 300°F | Table 841.1.8-1 (B31.8-2016) |
| Temperature factor T, steel | 0.933 at 350°F | Table 841.1.8-1 (B31.8-2016) |
| Temperature factor T, steel | 0.900 at 400°F | Table 841.1.8-1 (B31.8-2016) |
| Temperature factor T, steel, the table's last row | 0.867 at 450°F | Table 841.1.8-1 (B31.8-2016) |
| Allowed buildup, line above 72% SMYS at MAOP | 1.04 × MAOP | para. 845.4.1 (B31.8-2016) |
| Allowed buildup, line at or below 72% SMYS, the lesser of | 1.10 × MAOP | para. 845.4.1 (B31.8-2016) |
| ↳ and the pressure that makes a hoop stress of | 75% of SMYS | para. 845.4.1 (B31.8-2016) |
| Strength test minimum, Location Classes 1 and 2 | 1.25 × MOP | Table 841.3.2-1 (B31.8-2016) |
| Strength test minimum, Location Classes 3 and 4 | 1.50 × MOP | Table 841.3.2-1 (B31.8-2016) |
| Strength test maximum with air, Location Class 2 | 1.25 × design pressure | Table 841.3.2-1 (B31.8-2016) |
| Strength test hold | 2 h | para. 841.3.2(d) (B31.8-2016) |
| Pneumatic leak test minimum | 1.10 × design pressure | para. 345.5.4 (B31.3-2020) |
| Pneumatic leak test maximum | 1.33 × design pressure | para. 345.5.4 (B31.3-2020) |
| Leak test hold | 10 min | para. 345.2.2(a) (B31.3-2020) |
| Test relief set margin over test pressure, the lesser of | 50 psi | para. 345.5.2 (B31.3-2020) |
| ↳ or this fraction of the test pressure | 0.10 | para. 345.5.2 (B31.3-2020) |
| SMYS of line pipe Grade B | 35,000 psi | API 5L |
| SMYS of X42 | 42,000 psi | API 5L |
| SMYS of X52 | 52,000 psi | API 5L |
| SMYS of X60 | 60,000 psi | API 5L |
| SMYS of X70 | 70,000 psi | API 5L |

Paragraph numbers and values are from the 2016 edition of B31.8 and the 2020 edition of B31.3, the free PDFs this guide uses. Confirm each in the edition you work to.
