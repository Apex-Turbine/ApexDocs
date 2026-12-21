# Regular Expressions

Regular expressions let you match and filter signal names, parameter names, and text patterns inside **APEX DX** (for example in the **Signals\*** and **Parameters\*** Designer elements). Features that support regular expressions state so in their documentation.

## Common Engineering Examples

| Pattern | What It Matches |
| :--- | :--- |
| `^SG0[1-9]$` | Exact strain gage channels `SG01` through `SG09` |
| `^SG\d+[AB]$` | Strain gage channels ending in `A` or `B` (for example `SG12A`, `SG03B`) |
| `ACC_.*_X` | Any accelerometer channel containing `_X` (for example `ACC_BRG1_X`, `ACC_FRONT_X`) |
| `^T[1-4]_\d{2}$` | Temperature channels such as `T1_01`, `T3_14` |
| `^(N1\|N2)$` | Exact rotor speed parameters `N1` or `N2` |
| `^P\d+_(IN\|OUT)$` | Pressure parameters such as `P3_IN` or `P12_OUT` |
| `^VIB(?!.*_AUX)` | Channels starting with `VIB` except those containing `_AUX` |

## Basic Concepts

Regular expressions are built from characters, character sets, quantifiers, and anchors:

- **Literal Characters:** Most letters and digits match themselves (for example, `SG` matches `SG`).
- **Character Sets (`[...]`):** Matches any single character inside the brackets. `[ABCD]` or `[A-D]` matches `A`, `B`, `C`, or `D`; `[^0-9]` matches any character that is **not** a digit.
- **Alternation (`|`):** Matches either the expression on the left or right (for example, `ACC|DISP` matches `ACC` or `DISP`).
- **Grouping (`(...)`):** Groups sub-expressions so quantifiers or alternation apply together (for example, `^(SG|TC)\d+$`).
- **Anchors (`^`, `$`, `\b`):** Specify positions in the name rather than characters—`^` matches the start, `$` matches the end, and `\b` matches a word boundary.

For example, to match integers from `0` to `99` as the entire text:

- `[0-9]{1,2}` matches `0`–`99` anywhere inside a name (such as `SG05A`).
- `^\d{1,2}$` matches only when the entire string is a 1- or 2-digit number.

## Special Characters & Shorthands

| Element | Meaning |
| :--- | :--- |
| `c` | Matches the character `c` itself (unless it has a special meaning). |
| `\c` | Escapes a special character so it matches literally (for example `\.` matches a literal dot `.`, `\+` matches `+`, `\^` matches `^`). |
| `.` (dot) | Matches any single character. |
| `\d` | Matches any digit (`0`–`9`). |
| `\D` | Matches any non-digit character. |
| `\s` | Matches any whitespace character (space, tab, newline). |
| `\S` | Matches any non-whitespace character. |
| `\w` | Matches any word character (letters, digits, or underscore `_`). |
| `\W` | Matches any non-word character. |
| `\n` | Backreference to the `n`-th captured group (`\1`, `\2`, etc.). |

## Character Sets

Inside square brackets `[...]`, most special characters behave as literals, with two exceptions:

| Symbol | Meaning |
| :--- | :--- |
| `^` | Negates the set when placed immediately after `[`. For example, `[^XYZ]` matches any character except `X`, `Y`, or `Z`. |
| `-` | Defines a character range. For example, `[A-Z]` matches any uppercase letter; `[0-9]` matches any digit. |

## Quantifiers

By default, every element matches exactly once. Add a quantifier immediately after an element or group:

| Quantifier | Meaning | Engineering Example |
| :--- | :--- | :--- |
| `E?` | Zero or one occurrence (optional) | `SG0?\d` matches `SG5` or `SG05` |
| `E+` | One or more occurrences | `CH\d+` matches `CH1`, `CH12`, `CH104` |
| `E*` | Zero or more occurrences | `ACC_.*_Y` matches `ACC__Y`, `ACC_1_Y`, `ACC_FWD_Y` |
| `E{n}` | Exactly `n` occurrences | `SG\d{2}` matches `SG01`, `SG99` (not `SG1`) |
| `E{n,}` | At least `n` occurrences | `P\d{2,}` matches `P10`, `P100` (not `P5`) |
| `E{n,m}` | Between `n` and `m` occurrences | `CH\d{1,3}` matches `CH1` through `CH999` |
| `E{,m}` | At most `m` occurrences | `A\d{,2}` matches `A`, `A1`, `A12` |

> [!TIP]
> To apply a quantifier to multiple characters, wrap them in parentheses: `(CH)+` matches `CH` or `CHCH`, whereas `CH+` matches `CH`, `CHH`, and so on.

## Assertions & Lookaheads

Assertions test conditions at a position in the string without consuming characters:

| Assertion | Meaning | Example |
| :--- | :--- | :--- |
| `^` | Start of the string | `^ACC_` matches channel names starting with `ACC_` |
| `$` | End of the string | `_X$` matches channel names ending with `_X` |
| `\b` | Word boundary | `\bN1\b` matches `N1` without matching `N10` |
| `\B` | Non-word boundary | `\B1\B` matches `1` inside `SG1A` (not at the start or end) |
| `(?=E)` | Positive lookahead (must be followed by `E`) | `^SG\d+(?=A)` matches `SG01` in `SG01A` (not `SG01B`) |
| `(?!E)` | Negative lookahead (must **not** be followed by `E`) | `^ACC_(?!CAL)` matches `ACC_` channels except `ACC_CAL...` |
