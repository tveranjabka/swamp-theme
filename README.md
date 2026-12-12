# Swamp

A dark VS Code theme for C++: **Darcula** (JetBrains / CLion) syntax colors on top of a
**Gruvbox Dark Soft** workbench (background, explorer, tabs, panels, terminal).

## Code (Darcula-based)

| Element | Color |
|---|---|
| Plain text, operators | `#A9B7C6` |
| Variables, parameters, class fields | `#EDE5CF` (globals/statics in *italic*) |
| Keywords, `true/false/nullptr/this`, `;` `,` | `#CC7832` |
| Functions and methods | `#FFC66D` |
| Classes, structs, unions | `#FABD2F` |
| Namespaces | `#B5B6E3` |
| Template parameters | `#20999D` |
| `#include`, `#define`, `#pragma`, `[[attributes]]` | `#908B25` |
| Macro names, enum types and enumerators | `#BEF28A` |
| Strings | `#6A8759` |
| Numbers | `#6897BB` |
| Comments | `#808080` |
| Doc comments (Doxygen) | `#629755` *italic* |

## Workbench (Gruvbox Dark Soft)

Background `#32302F`, panels `#3C3836`, UI text `#EBDBB2`, active tab accent `#D65D0E`.

## Semantic highlighting

Telling apart globals vs. locals, fields, template parameters and macros requires
semantic highlighting, provided by the **Microsoft C/C++** or **clangd** extension.
Make sure `"editor.semanticHighlighting.enabled": true` is set in `settings.json` (it is by default).

## Installation

Download the `.vsix` from [Releases](https://github.com/tveranjabka/swamp-theme/releases), then either:

- In VS Code: **Extensions** (Ctrl+Shift+X) → **⋯** → **Install from VSIX...**
- Or from a terminal:
  ```
  code --install-extension swamp-theme-2.2.1.vsix
  ```

Then pick the theme: **Ctrl+K Ctrl+T** → **Swamp**.
Open `samples/demo.cpp` to check the colors.

## Customizing colors

The palettes `G` (Gruvbox) and `D` (Darcula) are at the top of `tools/build_theme.py`.
After editing, rebuild the theme and the package:

```
python3 tools/build_theme.py
npx @vscode/vsce package
```

## License

[MIT](LICENSE)
